import argparse
import json
import logging
import os
import re
import hashlib
from collections import defaultdict
from datetime import datetime
from pint import UnitRegistry

import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

ureg = UnitRegistry()
# Some unit aliases to help pint parse nonstandard unit strings
UNIT_ALIASES = {
    "mm": "millimeter",
    "millimetre": "millimeter",
    "millimeter": "millimeter",
    "cm": "centimeter",
    "in": "inch",
    "inch": "inch",
    "inches": "inch",
    "kg": "kilogram",
    "g": "gram",
    "gramme": "gram",
    "lb": "pound",
    "lbs": "pound",
    "oz": "ounce"
}

NUM_UNIT_RE = re.compile(r"([0-9]*\.?[0-9]+)\s*([a-zA-Z%]+)")


def load_json(path):
    logger.info(f"Loading JSON from {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(s):
    if s is None:
        return None
    s = str(s)
    # strip HTML-like tags, control chars
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace('\n', ' ').replace('\r', ' ')
    s = re.sub(r"\s+", " ", s)
    s = s.strip()
    return s


def parse_num_unit(s):
    """Attempt to extract a numeric value and normalize to canonical unit using pint.
    Returns (value, canonical_unit) or (None, None) if not parsable.
    """
    if not s:
        return None, None
    s = str(s).strip().lower()
    # quick regex to find the first number+unit
    m = NUM_UNIT_RE.search(s)
    if not m:
        return None, None
    try:
        val = float(m.group(1))
        unit_raw = m.group(2).lower()
        unit_name = UNIT_ALIASES.get(unit_raw, unit_raw)
        # try create a pint quantity and reduce to a sensible base
        q = val * ureg(unit_name)
        # For length units convert to millimeter, mass -> gram, volume -> milliliter
        if q.check(ureg.millimeter.dimensionality):
            q2 = q.to(ureg.millimeter)
            return float(q2.magnitude), "millimeter"
        if q.check(ureg.gram.dimensionality):
            q2 = q.to(ureg.gram)
            return float(q2.magnitude), "gram"
        if q.check(ureg.liter.dimensionality):
            q2 = q.to(ureg.milliliter)
            return float(q2.magnitude), "milliliter"
        # fallback: return base units as pint gives
        q_base = q.to_base_units()
        return float(q_base.magnitude), str(q_base.units)
    except Exception as e:
        # not parsable by pint; return extracted parts
        logger.debug(f"pint parse failed for '{s}': {e}")
        try:
            val = float(m.group(1))
            unit_raw = m.group(2).lower()
            unit_name = UNIT_ALIASES.get(unit_raw, unit_raw)
            return val, unit_name
        except Exception:
            return None, None


def canonical_key(k):
    if k is None:
        return None
    k = str(k).strip().lower()
    k = re.sub(r"[^a-z0-9_]+", "_", k)
    k = re.sub(r"_+", "_", k)
    return k


def fingerprint_doc(doc):
    """Create a stable fingerprint from title + vendor + sorted key attributes."""
    title = normalize_text(doc.get("title") or "").lower()
    vendor = normalize_text(doc.get("vendor") or "").lower()
    # use key attribute pairs
    attrs = doc.get("attributes") or []
    key_parts = []
    for a in attrs:
        k = canonical_key(a.get("attr_key")) or ""
        v = normalize_text(a.get("attr_value") or "").lower()
        key_parts.append(f"{k}:{v}")
    key_parts.sort()
    base = "|".join([title, vendor, "||".join(key_parts)])
    h = hashlib.sha1(base.encode("utf-8")).hexdigest()
    return h


def score_doc_completeness(doc):
    """Simple completeness score (higher is better) for tie-breaking during dedupe."""
    score = 0
    for k in ["title", "description", "vendor", "price", "stock"]:
        if doc.get(k) not in (None, "", []) and str(doc.get(k)).strip():
            score += 1
    # count filled attributes
    attrs = doc.get("attributes") or []
    score += min(5, len([a for a in attrs if a.get("attr_value")]))
    return score


def clean_product(raw):
    p = {}
    # copy simple fields
    p["product_id"] = raw.get("product_id") or raw.get("id") or raw.get("sku")
    p["title"] = normalize_text(raw.get("title") or raw.get("name") or "")
    p["description"] = normalize_text(raw.get("description") or raw.get("long_description") or "")
    p["vendor"] = normalize_text(raw.get("vendor") or raw.get("brand") or "")
    # price/stock
    try:
        p["price"] = float(raw.get("price")) if raw.get("price") not in (None, "") else None
    except Exception:
        p["price"] = None
    try:
        p["stock"] = int(raw.get("stock")) if raw.get("stock") not in (None, "") else None
    except Exception:
        p["stock"] = None
    p["currency"] = raw.get("currency") or raw.get("price_currency")
    # categories
    cats = raw.get("categories") or raw.get("category") or []
    if isinstance(cats, str):
        cats = [c.strip() for c in cats.split(",") if c.strip()]
    p["categories"] = [c.strip() for c in cats]

    # attributes: try to normalize into list of {attr_key, attr_value, normalized_numeric, normalized_unit}
    raw_attrs = raw.get("attributes") or []
    normalized_attrs = []
    if isinstance(raw_attrs, dict):
        # convert dict-style attributes to list
        for k, v in raw_attrs.items():
            normalized_attrs.append({"attr_key": canonical_key(k), "attr_value": normalize_text(v)})
    else:
        for a in raw_attrs:
            if isinstance(a, dict):
                key = a.get("key") or a.get("attr_key") or a.get("name")
                val = a.get("value") or a.get("attr_value") or a.get("val")
                normalized_attrs.append({"attr_key": canonical_key(key), "attr_value": normalize_text(val)})
            else:
                # maybe a string like "Weight: 50 kg"
                s = normalize_text(a)
                if ":" in s:
                    k, v = s.split(":", 1)
                    normalized_attrs.append({"attr_key": canonical_key(k), "attr_value": normalize_text(v)})
                else:
                    normalized_attrs.append({"attr_key": None, "attr_value": s})

    # parse numeric units
    for na in normalized_attrs:
        val = na.get("attr_value")
        num, unit = parse_num_unit(val)
        na["normalized_numeric"] = num
        na["normalized_unit"] = unit

    p["attributes"] = normalized_attrs

    # any other raw fields we want to carry
    p["raw"] = {k: raw.get(k) for k in raw.keys() if k not in ("title","description","attributes","price","stock","vendor","categories")}

    return p


def build_orders_index(orders_list):
    """Return a dict product_id -> {orders_count, total_qty, total_revenue, last_order_date}"""
    idx = defaultdict(lambda: {"orders_count": 0, "total_qty": 0, "total_revenue": 0.0, "last_order_date": None})
    for o in orders_list:
        try:
            items = o.get("items") or o.get("order_items") or []
            order_date = o.get("order_date") or o.get("date")
            if order_date:
                try:
                    parsed = pd.to_datetime(order_date)
                except Exception:
                    parsed = None
            else:
                parsed = None
            for it in items:
                pid = it.get("product_id") or it.get("sku")
                qty = it.get("quantity") or it.get("qty") or it.get("count") or 1
                price = it.get("price") or it.get("unit_price") or 0
                try:
                    qty = float(qty)
                except Exception:
                    qty = 1
                try:
                    price = float(price)
                except Exception:
                    price = 0.0
                if not pid:
                    continue
                rec = idx[pid]
                rec["orders_count"] += 1
                rec["total_qty"] += qty
                rec["total_revenue"] += qty * price
                if parsed is not None:
                    if rec["last_order_date"] is None or parsed > rec["last_order_date"]:
                        rec["last_order_date"] = parsed
        except Exception as e:
            logger.debug(f"Skipping malformed order: {e}")
    # convert timestamps to iso
    for k, v in idx.items():
        if v["last_order_date"] is not None:
            v["last_order_date"] = v["last_order_date"].isoformat()
    return idx


def dedupe_products(cleaned):
    """Group by fingerprint and pick best candidate per fingerprint."""
    groups = defaultdict(list)
    for p in cleaned:
        fp = fingerprint_doc(p)
        p["_fingerprint"] = fp
        groups[fp].append(p)

    results = []
    for fp, docs in groups.items():
        if len(docs) == 1:
            results.append(docs[0])
            continue
        # pick doc with max orders_count, then completeness score
        docs_sorted = sorted(docs, key=lambda d: (d.get("orders_count") or 0, score_doc_completeness(d)), reverse=True)
        best = docs_sorted[0]
        # annotate duplicates
        best["duplicates"] = [d.get("product_id") for d in docs if d.get("product_id") != best.get("product_id")]
        results.append(best)
    return results


def main(products_path, orders_path, out_path):
    products_raw = load_json(products_path)
    orders_raw = load_json(orders_path) if orders_path and os.path.exists(orders_path) else []

    orders_idx = build_orders_index(orders_raw)
    logger.info(f"Built orders index for {len(orders_idx)} products")

    cleaned = []
    for raw in products_raw:
        try:
            p = clean_product(raw)
            pid = p.get("product_id")
            if pid and pid in orders_idx:
                p.update(orders_idx[pid])
            else:
                p["orders_count"] = 0
                p["total_qty"] = 0
                p["total_revenue"] = 0.0
                p["last_order_date"] = None
            cleaned.append(p)
        except Exception as e:
            logger.warning(f"Failed to clean product {raw.get('product_id') or raw.get('id')}: {e}")

    logger.info(f"Cleaned {len(cleaned)} products. Running dedupe...")
    deduped = dedupe_products(cleaned)
    logger.info(f"After dedupe: {len(deduped)} products")

    # Write output
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(deduped, f, ensure_ascii=False, indent=2)
    logger.info(f"Wrote cleaned products to {out_path}")




main('products.json', 'orders.json', 'cleaned_products.json')
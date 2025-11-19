# B2B Search Solution — ELK Stack Implementation

This README explains how to build, clean, index, search, boost relevance, and personalize a **B2B ecommerce search experience** using the ELK (Elasticsearch / OpenSearch) stack.

The solution uses the provided datasets:

* `products.json` (10,000 raw messy product records)
* `orders.json` (1,000 historical B2B orders)
* `synonyms.json` (synonym pairs)
* `categories.json` (clean and messy category hierarchies)

---

## Project Structure

```
├── clean_products.py       
├── cleaned_products.json   
├── mapping.json            
├── bulk_index.py           
├── search_queries.md       
├── README.md               
```

---

## 1. Data Cleaning (`clean_products.py`)

This script performs:

* Key normalization for messy attributes (`hp`, `opwer_hp`, `powerhp` → `hp`)
* Text fixing (lowercasing, trimming, typo corrections)
* Unit normalization (kg/lbs/oz → consistent SI units)
* Duplicate detection using fingerprinting
* Category cleanup using `categories.json`
* Missing-field filling (prices, availability, unknown vendors)

**Run:**

```
python clean_products.py 
```

---

## 2. Index Design (`mapping.json`)

Mapping includes:

* Custom analyzers:

  * `text_with_synonyms` → uses synonyms.json
  * `text_with_fuzziness` → for messy spellings
    * Nested attributes for product specifications
### Text fields (title, description, attributes.attr_value)

    * Mapped as text with custom standard_lower analyzer.

    * Ensures case-insensitive search, cleaner tokenization, and support for fuzzy matching.

### Structured identifiers (product_id, vendor, categories)

    * Mapped as keyword.

    * Allows exact matching, aggregations, and faceted navigation (e.g., top vendors, top categories).

### Nested attributes

    * attributes is mapped as "type": "nested".

    * Prevents cross-attribute contamination (e.g., diameter=50 matching color=red).

    * Supports nested queries and boosting on specific attribute values (like HP, voltage, diameter).

### Normalized numeric values

    * normalized_numeric: double, normalized_unit: keyword.

    *Allows unit inconsistencies (kg/lb/oz, 3HP vs 3 hp) to be pre-standardized during ingestion.

    *Enables numeric range filtering later if needed.

### Raw product metadata

raw.

    * fields stored as keyword/text for debugging and enrichment (inventory_status, supplier_rating, region_availability).

    *    Useful for future ranking signals (boost in-stock, boost high supplier rating).

### Order statistics fields

    * orders_count, total_qty, total_revenue stored as numeric.

    * These allow popularity-based boosting or personalization per user persona.

### Fingerprint field

    *_fingerprint stored as keyword+text.

    *Can be used for de-duplication or similarity checks.
    * Fields marked as:

      * **searchable**: `title`, `description`, `attributes.attr_value`
      * **filterable**: `categories`, `raw.inventory_status`, `vendor`
      * **boosted**: `title`, `vendor`, `raw.supplier_rating`

**Create Index:**

```
PUT /lilo_products
{ ...mapping.json... }
```

---

## 3. Bulk Ingestion (`bulk_index.py`)

Script indexes all cleaned products into Elasticsearch using authentication.

**Run:**

```
python bulk_index.py
```

---

## 4. Baseline Search Queries

Examples:

### Basic keyword search

```
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "nitrile glove bulk pack",
      "fields": ["title^3", "description", "attributes.attr_value"]
    }
  }
}
```



### Category-aware search

```
"should": [
  { "match": { "categories": "pump" } }
]
```

---

## 5. Boosting & Relevance Strategy

Boosting handles:

* Vendor trustworthiness (top vendors receive score boost)
* Stock availability (in-stock > low-stock > out-of-stock)
* Supplier rating boosting
* Reducing noise from irrelevant categories (e.g., Makeup when searching machinery)
* Attribute-based boosting (e.g., matching `3 HP` pumps)

### Final Boosted Query (used in project)

Includes:

* Multi-match lexical relevance
* Nested attribute match for HP, LPM, diameter, etc.
* Vendor boost (Top 10 vendors based on aggregation)
* Stock boost
* Supplier rating factor
* Category penalties

---

## 6. Handling Messy Data

Techniques implemented:

* **Synonyms:** ʻgloves → hand gloves`, `PVC → polyvinyl`
* **Fuzzy matching:** to handle typos (`opwer_hp`, `bulkapck`)
* **Spell correction:** using Elasticsearch fuzziness AUTO
* **Query expansion:** using domain synonyms (e.g., `pump`, `sewage pump`, `weir pump`)
* **Unit normalization:** consistent SI units simplify range queries
* **Deduplication:** fingerprint checksum eliminates duplicates

---

## 7. User-Level Personalization

We implemented two personas:

### 1) Procurement Manager

* Boost bulk-pack items
* Boost high supplier rating
* Boost in-stock inventory

### 2) Field Technician / Engineer

* Boost exact spec match (HP, mm, LPM)
* Boost items previously ordered by their org
* Reduce weight on vendor brand loyalty

---

## 8. Suggestions for Production

* Maintain a **Synonym Dictionary Management UI**
* Maintain **Category Taxonomy Update Pipeline**
* Add **Relevance A/B Testing Framework**
* Add **Data Quality Dashboard** (missing units, attribute anomalies)

### Monitoring Metrics

* Search-to-click rate
* Zero-result queries
* Low-relevance complaints
* Funnel conversion

---

## 9. Example Runbook

### Daily

* Check ingestion logs
* Review zero-result queries
* Validate synonyms additions

### Weekly

* Recalculate top vendors (based on orders + supplier rating)
* Re-run relevance tests

### Monthly

* Evaluate new relevance models (BM25 tuning, vector search upgrade)

---


---

### This README covers all requirements:

* Index & mapping decisions
* Cleaning logic
* Search examples
* Robustness strategies
* Personalization
* Boosting logic
* Maintainability plan

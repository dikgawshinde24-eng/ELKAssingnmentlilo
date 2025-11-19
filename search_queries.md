# Elasticsearch Product Search Queries

This document contains a comprehensive set of Elasticsearch queries for the `lilo_products` index, demonstrating various search patterns and techniques.

## 1. Baseline Multi-Field Search

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "nitrile glove bulk pack",
      "fields": ["title^5", "description^2", "attributes.attr_value^3"],
      "fuzziness": "AUTO"
    }
  }
}
```

**Output:**
```
{
  "took": 17,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 4709,
      "relation": "eq"
    },
    "max_score": 52.214466,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "1T2710V66X",
        "_score": 52.214466,
        "_source": {
          "product_id": "1T2710V66X",
          "title": "Nitrile Gloves bulk pack",
          "description": "moulding high-flow food-grade tomato coloured PVC stainless steel heavy duty economy colour red",
          "vendor": "Cordillera Steel",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "504ada52a315f96b0dd64e7a",
            "sku": "1T2710V66X",
            "unit_of_measure": "oz",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "BR",
              "PE"
            ],
            "supplier_rating": 3.5,
            "inventory_status": "low_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "0e9c4b69cface026f2c64eef8837c5de1cf0488a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "CKWYZ",
        "_score": 52.214466,
        "_source": {
          "product_id": "CKWYZ",
          "title": "Nitrile Gloves bulk pack",
          "description": "color blue abrasive moulding kit colour red heavy duty aftermarket premium",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Hand Tools>Wrenches"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "amterial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "0a3d3f7bc144febf1a97ae3f",
            "sku": "CKWYZ",
            "unit_of_measure": "kgs",
            "category": "Tools>Hand Tools>Wrenches",
            "region_availability": [
              "US",
              "PE",
              "CR"
            ],
            "supplier_rating": 4.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3557fc89c16cf97ca97bd40b6a9fb224e9ae61c1"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "OO432ERCX",
        "_score": 52.214466,
        "_source": {
          "product_id": "OO432ERCX",
          "title": "Nitrile Gloves bulk pack",
          "description": "moulding food-grade aftermarket industrial grade abrasive replacement kit aftermarket 5 hp corrosion resistant tomato low-noise bulk pack water pumps",
          "vendor": "United",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Water Pumps"
          ],
          "attributes": [
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "blukpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "8f339ca195b91108a2c42660",
            "sku": "OO432ERCX",
            "unit_of_measure": "kg",
            "category": "Industrial>Pumps>Water Pumps",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "bf2fe670fcff17f4bb768b42d9bc38ecc5319aae"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "EJUXHQ-193",
        "_score": 52.214466,
        "_source": {
          "product_id": "EJUXHQ-193",
          "title": "Nitrile Gloves bulk pack",
          "description": "low-noise replacement molding tomato tomato colored tomato colored high-flow waterproof stainless steel moulding economy polycarbonate tomato coloured OEM",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "apck_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "idameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5b0d98cf1316244f39d9517b",
            "sku": "EJUXHQ-193",
            "unit_of_measure": "ml",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 3,
            "inventory_status": "low_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "43bf7f66c414f6b1d3f8dc89f7549596f79e606a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "0FCCXHYP4",
        "_score": 52.214466,
        "_source": {
          "product_id": "0FCCXHYP4",
          "title": "Nitrile Gloves bulk pack",
          "description": "high-flow 3 hp corrosion resistant tomato coloured 3 hp molding tomato coloured premium corrosion resistant color blue industrial grade kit OEM economy abrasive grinders",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "packs_ize",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f370d32b7ccc1601eb376ae1",
            "sku": "0FCCXHYP4",
            "unit_of_measure": "kg.",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR",
              "MX",
              "ES"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "low_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "021af88e1f5b257ddb59036a31b0979b2c19d2d6"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HH5E3S5Q",
        "_score": 52.214466,
        "_source": {
          "product_id": "HH5E3S5Q",
          "title": "Nitrile Gloves bulk pack",
          "description": "heavy duty corrosion resistant tomato 3 hp replacement tomato tomato food-grade food-grade moulding bulk pack stainless steel tomato coloured 3 hp",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Hand Tools>Wrenches"
          ],
          "attributes": [
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "dfdd3facf5e00d09cef76a78",
            "sku": "HH5E3S5Q",
            "unit_of_measure": "L",
            "category": "Tools>Hand Tools>Wrenches",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "15ac48b741006f929f188689798427dc5973e871"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "V711DB6X_008",
        "_score": 52.214466,
        "_source": {
          "product_id": "V711DB6X_008",
          "title": "Nitrile Gloves bulk pack",
          "description": "food-grade tomato tomato coloured colour red food-grade molding food-grade bulk pack color blue industrial grade abrasive 5 hp stainless steel premium colour red bulk pack replacement wrenches",
          "vendor": "Andina Equpi",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Hand Tools>Wrenches"
          ],
          "attributes": [
            {
              "attr_key": "coolr",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "coloru",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "fdb40fe6803e837e3ba6115d",
            "sku": "V711DB6X_008",
            "unit_of_measure": "fl oz",
            "category": "Tools>Hand Tools>Wrenches",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "342cb9eb229c5ee3234da6cf26868e983b766d48"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "6KT8NO",
        "_score": 52.214466,
        "_source": {
          "product_id": "6KT8NO",
          "title": "Nitrile Gloves bulk pack",
          "description": "industrial grade tomato colored polycarbonate tomato colored industrial grade low-noise PVC tomato aftermarket moulding industrial grade kit heavy duty molding abrasive heavy duty water pumps ### $$ %% @@",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Water Pumps"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "a23f94adcec25ff47cf2e47a",
            "sku": "6KT8NO",
            "unit_of_measure": "pcs",
            "category": "Industrial>Pumps>Water Pumps",
            "region_availability": [
              "ES",
              "BR"
            ],
            "supplier_rating": 4.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "98ff38c217e7c1f1dd756bccf65e56dc408dcfa7"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "3REYSD2",
        "_score": 52.214466,
        "_source": {
          "product_id": "3REYSD2",
          "title": "Nitrile Gloves bulk pack",
          "description": "tomato coloured bulk pack polycarbonate high-flow aftermarket low-noise 5 hp OEM heavy duty waterproof economy molding tomato polycarbonate tomato colored aftermarket replacement 5 hp pvc",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>Pipes>PVC"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "flow_rtae_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "12d046b3889bc71faef9145d",
            "sku": "3REYSD2",
            "unit_of_measure": "L",
            "category": "Plastics>Pipes>PVC",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "7d962616508bac1d828c5ee25736e0966bbb682c"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "B1YYQCISB",
        "_score": 52.214466,
        "_source": {
          "product_id": "B1YYQCISB",
          "title": "Nitrile Gloves bulk pack",
          "description": "moulding industrial grade corrosion resistant colour red OEM molding corrosion resistant aftermarket molding sewage",
          "vendor": "MegaTools",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "9284a51bb52ea3091150e222",
            "sku": "B1YYQCISB",
            "unit_of_measure": "kg.",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "ES",
              "CL"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "593224a187dcdea9235464abd1c28e1f27aa34bd"
        }
      }
    ]
  }
}
```

---

## 2. Strict AND Search

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "nitrile glove",
      "fields": ["title^4", "description"],
      "operator": "and"
    }
  }
}
```

**Output:**
```
{
  "took": 2,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1,
      "relation": "eq"
    },
    "max_score": 48.82991,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "RUWP9JXI9B",
        "_score": 48.82991,
        "_source": {
          "product_id": "RUWP9JXI9B",
          "title": "Nitrile Glove s5 hp",
          "description": "moulding molding food-grade PVC moulding molding OEM PVC bulk pack",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "8d839d829a47e3363d407bf2",
            "sku": "RUWP9JXI9B",
            "unit_of_measure": "Kilogram",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3b08cb70ece8128f345bd0b161d67c2d50617619"
        }
      }
    ]
  }
}
```

---

## 3. Phrase Search

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "match_phrase": { "title": "sewage pump" }
  }
}
```

**Output:**
```
{
  "took": 2,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 937,
      "relation": "eq"
    },
    "max_score": 4.756686,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "9Y4Z6GK5M4_084",
        "_score": 4.756686,
        "_source": {
          "product_id": "9Y4Z6GK5M4_084",
          "title": "Sewage Pump premium",
          "description": "molding premium tomato colored polycarbonate colour red tomato heavy duty 3 hp high-flow sewage pumps",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Sewage Pumps"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd37b59526c15ffddb27adec",
            "sku": "9Y4Z6GK5M4_084",
            "unit_of_measure": "pc",
            "category": "Industrial>Pumps>Sewage Pumps",
            "region_availability": [
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "a784fa0e3cf7b423ecb00d201f906507e8521cb3"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "FCTZMJY 311",
        "_score": 4.756686,
        "_source": {
          "product_id": "FCTZMJY 311",
          "title": "Sewage Pump molding",
          "description": "tomato PVC premium economy premium moulding 5 hp tomato coloured tomato coloured heavy duty 5 hp industrial grade replacement industrial grade polycarbonate lubricants",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "58dd5afddac006b77fdb6ccb",
            "sku": "FCTZMJY 311",
            "unit_of_measure": "Kilogram",
            "category": "Chem>Lubricants",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 3.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "485ec899029d43463e2aa14f8e7df957e2043092"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HACU5FYWM",
        "_score": 4.756686,
        "_source": {
          "product_id": "HACU5FYWM",
          "title": "Sewage Pump polycarbonate",
          "description": "bulk pack food-grade heavy duty tomato replacement tomato colored polycarbonate kit stainless steel 3 hp 3 hp abrasive tomato colored industrial grade",
          "vendor": "Global Bearings",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "mtaerial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "17f5e736adc051186cd434c3",
            "sku": "HACU5FYWM",
            "unit_of_measure": "lbs",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "PE",
              "US"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "eba3860bb03b5ca76f937fa63bf29b7f8b3f5f5d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "M9YDTUN",
        "_score": 4.756686,
        "_source": {
          "product_id": "M9YDTUN",
          "title": "Sewage Pump abrasive",
          "description": "moulding replacement food-grade stainless steel color blue industrial grade colour red premium ### $$ %% @@",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "powe_rhp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "a2428dad98bae810a0390fa3",
            "sku": "M9YDTUN",
            "unit_of_measure": "fl oz",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "AR",
              "MX"
            ],
            "supplier_rating": 2.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "0bcb9f10aca5f7377820444a592868ed8fdad5d5"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BMMBOR4W",
        "_score": 4.756686,
        "_source": {
          "product_id": "BMMBOR4W",
          "title": "Sewage Pump aftermarket",
          "description": "industrial grade PVC heavy duty moulding high-flow industrial grade colour red molding replacement molding 3 hp premium",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pcak_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "37d7650ec904da0419ff0bb0",
            "sku": "BMMBOR4W",
            "unit_of_measure": "fl oz",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR",
              "BR",
              "MX"
            ],
            "supplier_rating": 4.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "9708f39334b1f0eb0a03826a0061a614d2d3f66e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "PL6SGK7",
        "_score": 4.756686,
        "_source": {
          "product_id": "PL6SGK7",
          "title": "Sewage Pump tomato",
          "description": "tomato coloured waterproof tomato colored abrasive 3 hp polycarbonate aftermarket color blue food-grade abrasive 3 hp colour red 3 hp 5 hp moulding economy molding",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Hand Tools>Wrenches"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            }
          ],
          "raw": {
            "_id": "838c909c27ca383bc1a74298",
            "sku": "PL6SGK7",
            "unit_of_measure": "kgs",
            "category": "Tools>Hand Tools>Wrenches",
            "region_availability": [
              "PE",
              "MX",
              "CO"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "9f625c01f9ae52c57c23b0c4bea67b30ca1fb5ea"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HSBKD",
        "_score": 4.756686,
        "_source": {
          "product_id": "HSBKD",
          "title": "Sewage Pump PVC",
          "description": "high-flow heavy duty heavy duty PVC tomato coloured low-noise high-flow high-flow color blue premium replacement air compressors ### $$ %% @@",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_szie",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "f889824c6f32842e9243908a",
            "sku": "HSBKD",
            "unit_of_measure": "pc",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "ES",
              "US"
            ],
            "supplier_rating": 5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4d562cbb5eee25c66aa40fcd9b3f2d630ccf422f"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "DTEPIKY",
        "_score": 4.756686,
        "_source": {
          "product_id": "DTEPIKY",
          "title": "Sewage Pump molding",
          "description": "tomato colored PVC polycarbonate abrasive low-noise food-grade waterproof premium abrasive 3 hp stainless steel molding premium aftermarket tomato OEM 5 hp high-flow",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c3d40809ced29b7daa327b65",
            "sku": "DTEPIKY",
            "unit_of_measure": "pc",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "8bca3c4568c0a458ca50160e39870e45f61694eb"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "S7L3U3BL 037",
        "_score": 4.756686,
        "_source": {
          "product_id": "S7L3U3BL 037",
          "title": "Sewage Pump economy",
          "description": "low-noise corrosion resistant 5 hp polycarbonate colour red tomato low-noise PVC tomato coloured low-noise 3 hp industrial grade premium waterproof economy OEM low-noise ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d3fb32835dfa39cb940d9b9d",
            "sku": "S7L3U3BL 037",
            "unit_of_measure": "gallon",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "MX",
              "CL",
              "CO"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "acc98bc67deff3d9b3225945c3d6889c5af3027b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "3EXNPVG",
        "_score": 4.756686,
        "_source": {
          "product_id": "3EXNPVG",
          "title": "Sewage Pump aftermarket",
          "description": "OEM high-flow bulk pack tomato bulk pack tomato colored low-noise kit aftermarket kit tomato colored waterproof tomato colour red moulding premium aftermarket",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Power Cords>Cables"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "0cfea3d2182e3a93f3fd2fb8",
            "sku": "3EXNPVG",
            "unit_of_measure": "gal",
            "category": "Electrical>Power Cords>Cables",
            "region_availability": [
              "CR",
              "PE"
            ],
            "supplier_rating": 3.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "d18d47d9f3ff71b75a615b516543a2acd82d1ef4"
        }
      }
    ]
  }
}
```

---

## 4. Fuzzy Search

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "nitrlie glvoes",
      "fields": ["title","description","attributes.attr_value"],
      "fuzziness": "AUTO"
    }
  }
}
```

**Output:**
```

  "took": 11,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1198,
      "relation": "eq"
    },
    "max_score": 4.8372955,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "0T02WKYCL",
        "_score": 4.8372955,
        "_source": {
          "product_id": "0T02WKYCL",
          "title": "Nitrile Gloves economy",
          "description": "stainless steel high-flow kit moulding tomato coloured kit 3 hp replacement abrasive 5 hp polycarbonate abrasive moulding bulk pack bulk pack food-grade nitrile",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c303c6a0beb5e22d248b8581",
            "sku": "0T02WKYCL",
            "unit_of_measure": "L",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "CR",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "82ebc13bff1ce71361bb358d6f8d054e127cc215"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8U632",
        "_score": 4.8372955,
        "_source": {
          "product_id": "8U632",
          "title": "Nitrile Gloves PVC",
          "description": "aftermarket food-grade bulk pack premium waterproof color blue bulk pack heavy duty heavy duty tomato abrasive premium bulk pack low-noise economy bulk pack nitril ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "3de0aebfc600d2ed9b5d0cc0",
            "sku": "8U632",
            "unit_of_measure": "lbs",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CR",
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f4ea861e2f1d4872aad6bcf6e55c81fd3448c8a6"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "2K2VVOOFI",
        "_score": 4.8372955,
        "_source": {
          "product_id": "2K2VVOOFI",
          "title": "Nitrile Gloves waterproof",
          "description": "aftermarket OEM color blue molding abrasive OEM premium OEM kit ### $$ %% @@",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "bulkpcak",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5f15757013a0cd6aa9a2c44e",
            "sku": "2K2VVOOFI",
            "unit_of_measure": "units",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "ES",
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3f98b7c76bd8852f85ae4b1f637381b883ad63cc"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "L5TPYY",
        "_score": 4.8372955,
        "_source": {
          "product_id": "L5TPYY",
          "title": "Nitrile Gloves abrasive",
          "description": "corrosion resistant kit waterproof bulk pack economy colour red colour red waterproof aftermarket abrasive abrasive 5 hp low-noise low-noise molding high-flow OEM premium",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "b4e61d397893657d8207e572",
            "sku": "L5TPYY",
            "unit_of_measure": null,
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "AR",
              "CR",
              "ES"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e4beee8b6952054e4c311411527bdc1b664e55da"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "DQZUBM0RMR",
        "_score": 4.8372955,
        "_source": {
          "product_id": "DQZUBM0RMR",
          "title": "Nitrile Gloves polycarbonate",
          "description": "replacement high-flow food-grade bulk pack high-flow molding tomato colored heavy duty PVC premium high-flow tomato moulding premium industrial grade polycarbonate abrasive moulding respirators",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Masks>Respirators"
          ],
          "attributes": [
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "daimeter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2cc11ba5d5c5a1f1a3a1d2",
            "sku": "DQZUBM0RMR",
            "unit_of_measure": "fl oz",
            "category": "Safety>Masks>Respirators",
            "region_availability": [
              "ES",
              "US",
              "BR"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6678b09899789284ee9ae667c34fbac0b46ec4ad"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BPKZD85-283",
        "_score": 4.8372955,
        "_source": {
          "product_id": "BPKZD85-283",
          "title": "Nitrile Gloves OEM",
          "description": "low-noise tomato coloured kit 3 hp color blue moulding tomato coloured corrosion resistant stainless steel stainless steel bulk pack molding abrasive stainless steel low-noise",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "amterial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f16b56aa4a023be36b79b4cd",
            "sku": "BPKZD85-283",
            "unit_of_measure": "oz",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6105e92fc89f5b2d292c6d82fd5a9823b73eb554"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "LAUSKKHSAL",
        "_score": 4.8372955,
        "_source": {
          "product_id": "LAUSKKHSAL",
          "title": "Nitrile Gloves OEM",
          "description": "OEM high-flow tomato coloured heavy duty abrasive polycarbonate moulding moulding waterproof PVC corrosion resistant tomato coloured color blue kit molding polycarbonate high-flow polycarbonate",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltgae",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c079c46d07f1d59d735a40fc",
            "sku": "LAUSKKHSAL",
            "unit_of_measure": "g",
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "CL",
              "ES"
            ],
            "supplier_rating": 5,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "23088391eabe7901beddd90cdf28fb476bbfdc8a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "13DWW8DX 460",
        "_score": 4.8372955,
        "_source": {
          "product_id": "13DWW8DX 460",
          "title": "Nitrile Gloves moulding",
          "description": "colour red tomato coloured corrosion resistant industrial grade kit tomato coloured tomato colored bulk pack bulk pack kit high-flow heavy duty",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bab80855737457282f045cbe",
            "sku": "13DWW8DX 460",
            "unit_of_measure": "kgs",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e6d1ad07c7281bfc5b24046af9cfb43bbb0098c0"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "P1BY6V",
        "_score": 4.8372955,
        "_source": {
          "product_id": "P1BY6V",
          "title": "Nitrile Gloves waterproof",
          "description": "kit color blue stainless steel tomato coloured OEM polycarbonate tomato premium corrosion resistant PVC moulding kit economy",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f85b4154dfbbc00c0052a51a",
            "sku": "P1BY6V",
            "unit_of_measure": "Litres",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "735d555f5433b6a6930b3f134c52fa10721ebcb4"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "I0DSCJ1VO",
        "_score": 4.8372955,
        "_source": {
          "product_id": "I0DSCJ1VO",
          "title": "Nitrile Gloves replacement",
          "description": "industrial grade OEM industrial grade OEM colour red kit OEM colour red tomato colored abrasive colour red molding waterproof air compressors",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "91e980608d1e2bcf37a01bac",
            "sku": "I0DSCJ1VO",
            "unit_of_measure": "lbs",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "96a056b91166daec80abf1d3b5adff4a49d8a360"
        }
      }
    ]
  }
}
```

---

## 5. Autocomplete Search (ngram)

**Query:**
```json
POST /lilo_products/_search
{
  "query": { "match": { "title.ngram": "pvc pi" } }
}
```

**Output:**
```
{
  "took": 9,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1198,
      "relation": "eq"
    },
    "max_score": 4.8372955,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "0T02WKYCL",
        "_score": 4.8372955,
        "_source": {
          "product_id": "0T02WKYCL",
          "title": "Nitrile Gloves economy",
          "description": "stainless steel high-flow kit moulding tomato coloured kit 3 hp replacement abrasive 5 hp polycarbonate abrasive moulding bulk pack bulk pack food-grade nitrile",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c303c6a0beb5e22d248b8581",
            "sku": "0T02WKYCL",
            "unit_of_measure": "L",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "CR",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "82ebc13bff1ce71361bb358d6f8d054e127cc215"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8U632",
        "_score": 4.8372955,
        "_source": {
          "product_id": "8U632",
          "title": "Nitrile Gloves PVC",
          "description": "aftermarket food-grade bulk pack premium waterproof color blue bulk pack heavy duty heavy duty tomato abrasive premium bulk pack low-noise economy bulk pack nitril ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "3de0aebfc600d2ed9b5d0cc0",
            "sku": "8U632",
            "unit_of_measure": "lbs",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CR",
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f4ea861e2f1d4872aad6bcf6e55c81fd3448c8a6"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "2K2VVOOFI",
        "_score": 4.8372955,
        "_source": {
          "product_id": "2K2VVOOFI",
          "title": "Nitrile Gloves waterproof",
          "description": "aftermarket OEM color blue molding abrasive OEM premium OEM kit ### $$ %% @@",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "bulkpcak",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5f15757013a0cd6aa9a2c44e",
            "sku": "2K2VVOOFI",
            "unit_of_measure": "units",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "ES",
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3f98b7c76bd8852f85ae4b1f637381b883ad63cc"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "L5TPYY",
        "_score": 4.8372955,
        "_source": {
          "product_id": "L5TPYY",
          "title": "Nitrile Gloves abrasive",
          "description": "corrosion resistant kit waterproof bulk pack economy colour red colour red waterproof aftermarket abrasive abrasive 5 hp low-noise low-noise molding high-flow OEM premium",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "b4e61d397893657d8207e572",
            "sku": "L5TPYY",
            "unit_of_measure": null,
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "AR",
              "CR",
              "ES"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e4beee8b6952054e4c311411527bdc1b664e55da"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "DQZUBM0RMR",
        "_score": 4.8372955,
        "_source": {
          "product_id": "DQZUBM0RMR",
          "title": "Nitrile Gloves polycarbonate",
          "description": "replacement high-flow food-grade bulk pack high-flow molding tomato colored heavy duty PVC premium high-flow tomato moulding premium industrial grade polycarbonate abrasive moulding respirators",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Masks>Respirators"
          ],
          "attributes": [
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "daimeter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2cc11ba5d5c5a1f1a3a1d2",
            "sku": "DQZUBM0RMR",
            "unit_of_measure": "fl oz",
            "category": "Safety>Masks>Respirators",
            "region_availability": [
              "ES",
              "US",
              "BR"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6678b09899789284ee9ae667c34fbac0b46ec4ad"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BPKZD85-283",
        "_score": 4.8372955,
        "_source": {
          "product_id": "BPKZD85-283",
          "title": "Nitrile Gloves OEM",
          "description": "low-noise tomato coloured kit 3 hp color blue moulding tomato coloured corrosion resistant stainless steel stainless steel bulk pack molding abrasive stainless steel low-noise",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "amterial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f16b56aa4a023be36b79b4cd",
            "sku": "BPKZD85-283",
            "unit_of_measure": "oz",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6105e92fc89f5b2d292c6d82fd5a9823b73eb554"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "LAUSKKHSAL",
        "_score": 4.8372955,
        "_source": {
          "product_id": "LAUSKKHSAL",
          "title": "Nitrile Gloves OEM",
          "description": "OEM high-flow tomato coloured heavy duty abrasive polycarbonate moulding moulding waterproof PVC corrosion resistant tomato coloured color blue kit molding polycarbonate high-flow polycarbonate",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltgae",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c079c46d07f1d59d735a40fc",
            "sku": "LAUSKKHSAL",
            "unit_of_measure": "g",
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "CL",
              "ES"
            ],
            "supplier_rating": 5,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "23088391eabe7901beddd90cdf28fb476bbfdc8a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "13DWW8DX 460",
        "_score": 4.8372955,
        "_source": {
          "product_id": "13DWW8DX 460",
          "title": "Nitrile Gloves moulding",
          "description": "colour red tomato coloured corrosion resistant industrial grade kit tomato coloured tomato colored bulk pack bulk pack kit high-flow heavy duty",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bab80855737457282f045cbe",
            "sku": "13DWW8DX 460",
            "unit_of_measure": "kgs",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e6d1ad07c7281bfc5b24046af9cfb43bbb0098c0"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "P1BY6V",
        "_score": 4.8372955,
        "_source": {
          "product_id": "P1BY6V",
          "title": "Nitrile Gloves waterproof",
          "description": "kit color blue stainless steel tomato coloured OEM polycarbonate tomato premium corrosion resistant PVC moulding kit economy",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f85b4154dfbbc00c0052a51a",
            "sku": "P1BY6V",
            "unit_of_measure": "Litres",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "735d555f5433b6a6930b3f134c52fa10721ebcb4"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "I0DSCJ1VO",
        "_score": 4.8372955,
        "_source": {
          "product_id": "I0DSCJ1VO",
          "title": "Nitrile Gloves replacement",
          "description": "industrial grade OEM industrial grade OEM colour red kit OEM colour red tomato colored abrasive colour red molding waterproof air compressors",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "91e980608d1e2bcf37a01bac",
            "sku": "I0DSCJ1VO",
            "unit_of_measure": "lbs",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "96a056b91166daec80abf1d3b5adff4a49d8a360"
        }
      }
    ]
  }
}
```

---

## 6. Spell Correction Suggest

**Query:**
```json
POST /lilo_products/_search
{
  "suggest": {
    "sp": {
      "text": "nitrle glvoe",
      "term": { "field": "title" }
    }
  }
}
```

**Output:**
```
{
  "took": 18,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 0,
      "relation": "eq"
    },
    "max_score": null,
    "hits": []
  },
  "suggest": {
    "sp": [
      {
        "text": "nitrle",
        "offset": 0,
        "length": 6,
        "options": [
          {
            "text": "nitrile",
            "score": 0.8333333,
            "freq": 904
          },
          {
            "text": "nitrlie",
            "score": 0.8333333,
            "freq": 1
          },
          {
            "text": "nitril",
            "score": 0.6666666,
            "freq": 5
          },
          {
            "text": "nirtile",
            "score": 0.6666666,
            "freq": 2
          },
          {
            "text": "ntirile",
            "score": 0.6666666,
            "freq": 2
          }
        ]
      },
      {
        "text": "glvoe",
        "offset": 7,
        "length": 5,
        "options": [
          {
            "text": "glove",
            "score": 0.8,
            "freq": 1
          },
          {
            "text": "gloves",
            "score": 0.6,
            "freq": 907
          },
          {
            "text": "glovse",
            "score": 0.6,
            "freq": 1
          }
        ]
      }
    ]
  }
}
```

---

## 7. Numeric Search (50 mm Diameter)

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "nested": {
      "path": "attributes",
      "query": {
        "bool": {
          "must": [
            { "term": { "attributes.attr_key": "diameter_mm" } },
            { "range": { "attributes.normalized_numeric": { "gte": 49, "lte": 51 } } }
          ]
        }
      }
    }
  }
}
```

**Output:**
```
{
  "took": 1,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 0,
      "relation": "eq"
    },
    "max_score": null,
    "hits": []
  }
}

```

---

## 8. Fuzzy Attribute Key Match (3 HP)

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "nested": {
      "path": "attributes",
      "query": {
        "bool": {
          "must": [
            { "terms": { "attributes.attr_key": ["hp","opwer_hp","power_hp"] } },
            {
              "bool": {
                "should": [
                  { "match_phrase": { "attributes.attr_value": "3 hp" } },
                  { "range": { "attributes.normalized_numeric": { "gte": 2.9, "lte": 3.1 } } }
                ],
                "minimum_should_match": 1
              }
            }
          ]
        }
      }
    }
  }
}
```

**Output:**
```
{
  "took": 5,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1663,
      "relation": "eq"
    },
    "max_score": 5.049584,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "V6A5L",
        "_score": 5.049584,
        "_source": {
          "product_id": "V6A5L",
          "title": "Nitrile Gloves replcaement high-flow colour red",
          "description": "tomato high-flow heavy duty low-noise polycarbonate kit waterproof tomato colored heavy duty air compressors",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "bulkapck",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "opwer_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "a3bfa04681079bb2df691aa4",
            "sku": "V6A5L",
            "unit_of_measure": "Grams",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "BR",
              "MX"
            ],
            "supplier_rating": 3.8,
            "inventory_status": "low_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4926484a0d099f8235e7c3af3d2ae0c1c13e9764"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "WAZP705NE",
        "_score": 5.049584,
        "_source": {
          "product_id": "WAZP705NE",
          "title": "Sewage Pump color blue",
          "description": "abrasive replacement industrial grade polycarbonate OEM tomato colored industrial grade polycarbonate premium moulding",
          "vendor": "Nordic Compressors",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "opwer_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f5866cc537077b7baa6c10d0",
            "sku": "WAZP705NE",
            "unit_of_measure": "KG",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "CL",
              "BR",
              "US"
            ],
            "supplier_rating": 4.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "821b902a811c1524bedff1a863039f912669faf7"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "EH1DY9",
        "_score": 5.049584,
        "_source": {
          "product_id": "EH1DY9",
          "title": "Respirator Mask economy",
          "description": "aftermarket polycarbonate low-noise PVC molding tomato colored industrial grade tomato tomato premium kit high-flow moulding nitril",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "coolur",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "opwer_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "37156364191a80c1f8542f65",
            "sku": "EH1DY9",
            "unit_of_measure": "kg.",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 2.7,
            "inventory_status": "low_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "cc7987325b05714dc567af28a45fd54446a34f76"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "9Y4Z6GK5M4_084",
        "_score": 5.049584,
        "_source": {
          "product_id": "9Y4Z6GK5M4_084",
          "title": "Sewage Pump premium",
          "description": "molding premium tomato colored polycarbonate colour red tomato heavy duty 3 hp high-flow sewage pumps",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Sewage Pumps"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd37b59526c15ffddb27adec",
            "sku": "9Y4Z6GK5M4_084",
            "unit_of_measure": "pc",
            "category": "Industrial>Pumps>Sewage Pumps",
            "region_availability": [
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "a784fa0e3cf7b423ecb00d201f906507e8521cb3"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "JNLUUP",
        "_score": 5.049584,
        "_source": {
          "product_id": "JNLUUP",
          "title": "Air Compressor tomato colored polycarbonate PVC",
          "description": "5 hp OEM waterproof stainless steel kit low-noise stainless steel molding kit OEM corrosion resistant tomato colored 5 hp aftermarket tomato color",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "3245ecc9ae461fab1e6026e8",
            "sku": "JNLUUP",
            "unit_of_measure": "fl oz",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "PE",
              "BR"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "low_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3548b4c69bbebe5e50fcd8836d45be7420ace112"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "LKWH7NBN2",
        "_score": 5.049584,
        "_source": {
          "product_id": "LKWH7NBN2",
          "title": "Industrial Lubricant OEM",
          "description": "industrial grade heavy duty color blue aftermarket aftermarket premium waterproof PVC premium abrasive respirators",
          "vendor": "Gloabl Bearings",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Masks>Respirators"
          ],
          "attributes": [
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "oclor",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "a734c138ec811ac4e158c16f",
            "sku": "LKWH7NBN2",
            "unit_of_measure": "kgs",
            "category": "Safety>Masks>Respirators",
            "region_availability": [
              "CL",
              "US",
              "CR"
            ],
            "supplier_rating": 2.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "734bff1db0fda5bf335f54d15e668deea8f68cf2"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "PAKFJ",
        "_score": 5.049584,
        "_source": {
          "product_id": "PAKFJ",
          "title": "Sewage Pump industrial grade moulding heavy duty",
          "description": "industrial grade waterproof waterproof bulk pack high-flow colour red tomato colored 5 hp heavy duty stainless steel color blue industrial grade corrosion resistant food-grade food-grade economy bulk pack nitril ### $$ %% @@",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "diamteer_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "ff472dcb9d4e939bb44a7c0f",
            "sku": "PAKFJ",
            "unit_of_measure": "gal",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 2.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "af1f706582d4290425d46c353095057ba9fd79ec"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "OYBPIA5",
        "_score": 5.049584,
        "_source": {
          "product_id": "OYBPIA5",
          "title": "Water Pump corrosion resistant stainless steel",
          "description": "PVC tomato coloured heavy duty bulk pack aftermarket heavy duty replacement corrosion resistant 3 hp heavy duty PVC moulding kit corrosion resistant tomato moulding power cords",
          "vendor": "Nordic Compressors",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Cables>Power Cords"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "coolr",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "08857c562d83783bdfdc1fbb",
            "sku": "OYBPIA5",
            "unit_of_measure": "Grams",
            "category": "Electrical>Cables>Power Cords",
            "region_availability": [
              "US",
              "BR"
            ],
            "supplier_rating": 4.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "dd67035c68efc59d11978055266ccb7e7bcf8cec"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "7LBACM3",
        "_score": 5.049584,
        "_source": {
          "product_id": "7LBACM3",
          "title": "PVC Pipe economy tomato colored",
          "description": "waterproof aftermarket PVC heavy duty moulding heavy duty aftermarket low-noise moulding high-flow colour red moulding tomato colored OEM low-noise",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "bulpkack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "25509c7b1c9e18a44cc1d4ff",
            "sku": "7LBACM3",
            "unit_of_measure": "lbs",
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "fa1521c3687a15fafea817066fcc3322aa175e80"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "KVJ0C05ZN",
        "_score": 5.049584,
        "_source": {
          "product_id": "KVJ0C05ZN",
          "title": "Angle Grinder PVC aftermarket abrasive color",
          "description": "tomato 5 hp molding abrasive aftermarket stainless steel economy corrosion resistant abrasive stainless steel premium low-noise waterproof moulding corrosion resistant 3 hp power cords ### $$ %% @@",
          "vendor": "Acme",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Cables>Power Cords"
          ],
          "attributes": [
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "5a88cf2223c47298b20a0644",
            "sku": "KVJ0C05ZN",
            "unit_of_measure": "Liters",
            "category": "Electrical>Cables>Power Cords",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "219ea4f47bd7f81053160577c69fc36976250bde"
        }
      }
    ]
  }
}```

---

## 9. Category Boosting

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "bool": {
      "must": { "match": { "title": "grinder" } },
      "should": [
        { "term": { "categories": { "value": "Tools>Power Tools>Grinders", "boost": 3 } } }
      ]
    }
  }
}
```

**Output:**
```
{
  "took": 4,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 946,
      "relation": "eq"
    },
    "max_score": 11.917962,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "2H3RP3S0",
        "_score": 11.917962,
        "_source": {
          "product_id": "2H3RP3S0",
          "title": "Angle Grinder kit",
          "description": "corrosion resistant abrasive waterproof polycarbonate food-grade replacement moulding 3 hp molding food-grade moulding grinders",
          "vendor": "FlowTech",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "109f60508cb15bf2601dbdb9",
            "sku": "2H3RP3S0",
            "unit_of_measure": "gal",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR",
              "CL",
              "PE"
            ],
            "supplier_rating": 3.1,
            "inventory_status": "low_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "71fbd2bb8c15df5e8aff2f31e632274146b0ef3d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "R756SS",
        "_score": 11.917962,
        "_source": {
          "product_id": "R756SS",
          "title": "Angle Grinder PVC",
          "description": "tomato colored moulding bulk pack corrosion resistant OEM molding color blue low-noise tomato PVC replacement PVC polycarbonate molding polycarbonate aftermarket 3 hp colour red grinders",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "flo_wrate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diameetr",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "12e44bbc4bc40ee73bc3d7d9",
            "sku": "R756SS",
            "unit_of_measure": "pcs",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "PE",
              "UK"
            ],
            "supplier_rating": 3.3,
            "inventory_status": "low_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "69304b94a52ed24522702ea44bac9bd9294c0da5"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "EDP04",
        "_score": 11.917962,
        "_source": {
          "product_id": "EDP04",
          "title": "Angle Grinder replacement",
          "description": "bulk pack replacement heavy duty economy industrial grade food-grade economy molding premium waterproof tomato colored economy heavy duty moulding low-noise polycarbonate economy heavy duty grinders",
          "vendor": "Cordillera Steel",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "oclor",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f9afb62c2bcc768f9959a901",
            "sku": "EDP04",
            "unit_of_measure": "Liters",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR",
              "PE"
            ],
            "supplier_rating": 3.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "67a8130238483f54f004ed5d98fb8f586808782d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "JKU74NWA",
        "_score": 11.917962,
        "_source": {
          "product_id": "JKU74NWA",
          "title": "Angle Grinder abrasive",
          "description": "stainless steel waterproof waterproof tomato colored bulk pack waterproof food-grade stainless steel bulk pack food-grade moulding bulk pack food-grade stainless steel colour red replacement heavy duty heavy duty",
          "vendor": "Global Bearings",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "daimeter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rtae_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d225d9d26fbdf1847f45d169",
            "sku": "JKU74NWA",
            "unit_of_measure": "kgs",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "BR",
              "PE"
            ],
            "supplier_rating": 3.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "ee81e2fd4f2eba1610936f4a767fd4a172548fdd"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "OI4397",
        "_score": 11.917962,
        "_source": {
          "product_id": "OI4397",
          "title": "Angle Grinder premium",
          "description": "economy economy heavy duty PVC moulding high-flow waterproof abrasive OEM PVC bulk pack waterproof color blue moulding color",
          "vendor": "Nordic Compressors",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "volatge",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "pack_isze",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "dbe2128f75d26cb5319ea840",
            "sku": "OI4397",
            "unit_of_measure": null,
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "282edc63196d73286490765fe72704ad9358869f"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BHY33",
        "_score": 11.917962,
        "_source": {
          "product_id": "BHY33",
          "title": "Angle Grinder kit",
          "description": "",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameetr_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d379f27f81b253aefd3ffc88",
            "sku": "BHY33",
            "unit_of_measure": "Litres",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "edc61582e081241f4f23047047a3715097720146"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "XEXVA",
        "_score": 11.917962,
        "_source": {
          "product_id": "XEXVA",
          "title": "Angle Grinder molding",
          "description": "kit abrasive OEM tomato colour red 5 hp low-noise tomato coloured moulding stainless steel PVC tomato colored heavy duty tomato coloured moulding molding",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "4c6e4c2a526c61f6280309a2",
            "sku": "XEXVA",
            "unit_of_measure": "pc",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "CR",
              "UK"
            ],
            "supplier_rating": 3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "9a08e9fbef3b30b5abc7ffc04278bb18d162ca9c"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "L1KMT1G",
        "_score": 11.917962,
        "_source": {
          "product_id": "L1KMT1G",
          "title": "Angle Grinder abrasive",
          "description": "PVC low-noise kit waterproof molding 5 hp tomato coloured stainless steel OEM OEM waterproof molding 5 hp PVC abrasive economy molding grinders",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "packs_ize",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "7a8213856716f2b072b51c41",
            "sku": "L1KMT1G",
            "unit_of_measure": "litre",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "CO",
              "PE"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "80a1869318007aee29acfebe641880db4c284e20"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "JZOP7P",
        "_score": 11.670157,
        "_source": {
          "product_id": "JZOP7P",
          "title": "Angle Grinder tomato colored",
          "description": "low-noise colour red molding kit abrasive polycarbonate color blue waterproof bulk pack stainless steel colour red waterproof tomato colored low-noise colour red replacement high-flow industrial grade ### $$ %% @@",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "863f47ed5605458555f212b5",
            "sku": "JZOP7P",
            "unit_of_measure": "lb",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 4,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f5f7d2c7bf6000ace1e6db4c6725b0c3d8448ee0"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "4D8FD",
        "_score": 11.670157,
        "_source": {
          "product_id": "4D8FD",
          "title": "Angle Grinder tomato colored",
          "description": "waterproof 5 hp polycarbonate 3 hp colour red OEM high-flow kit OEM bulk pack OEM food-grade food-grade OEM polycarbonate moulding abrasive waterproof",
          "vendor": "MegaTools",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "matreia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5d26cb766aa8a3b8e4eb4301",
            "sku": "4D8FD",
            "unit_of_measure": "Grams",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "US",
              "BR"
            ],
            "supplier_rating": 2.9,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3b043bbb53972e67fdd293173e0d7c02b3addb17"
        }
      }
    ]
  }
}
```

---

## 10. Region Availability Filter

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "bool": {
      "must": { "match": { "title": "pump" } },
      "filter": { "term": { "raw.region_availability.keyword": "US" } }
    }
  }
}
```

**Output:**
```
{
  "took": 3,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 381,
      "relation": "eq"
    },
    "max_score": 1.9664418,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "HACU5FYWM",
        "_score": 1.9664418,
        "_source": {
          "product_id": "HACU5FYWM",
          "title": "Sewage Pump polycarbonate",
          "description": "bulk pack food-grade heavy duty tomato replacement tomato colored polycarbonate kit stainless steel 3 hp 3 hp abrasive tomato colored industrial grade",
          "vendor": "Global Bearings",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "mtaerial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "17f5e736adc051186cd434c3",
            "sku": "HACU5FYWM",
            "unit_of_measure": "lbs",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "PE",
              "US"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "eba3860bb03b5ca76f937fa63bf29b7f8b3f5f5d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "EHHCL6C0Z9",
        "_score": 1.9664418,
        "_source": {
          "product_id": "EHHCL6C0Z9",
          "title": "Water Pump replacement",
          "description": "replacement replacement industrial grade replacement stainless steel waterproof corrosion resistant 5 hp 3 hp industrial grade polycarbonate 5 hp low-noise molding tomato tomato ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "vlotage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "buklpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "ovlt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "cloour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "1939841be0a5f4920a74fcf9",
            "sku": "EHHCL6C0Z9",
            "unit_of_measure": null,
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "MX",
              "AR",
              "US"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "c564e0281f4397fb63953f3197b390565fe53a3e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "4ZZ1V24",
        "_score": 1.9664418,
        "_source": {
          "product_id": "4ZZ1V24",
          "title": "Water Pump PVC",
          "description": "economy polycarbonate corrosion resistant 5 hp moulding bulk pack tomato aftermarket tomato premium color blue bulk pack heavy duty colour red",
          "vendor": "Cordillear Steel",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "dimaeter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "fdd2965ec49873a13247771a",
            "sku": "4ZZ1V24",
            "unit_of_measure": "Grams",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CO",
              "US"
            ],
            "supplier_rating": 4.4,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "74308a0357fe702e6c75ef6bd7a04f0585de001a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "OT5CFEW-524",
        "_score": 1.9664418,
        "_source": {
          "product_id": "OT5CFEW-524",
          "title": "Water Pump abrasive",
          "description": "tomato colored 5 hp bulk pack low-noise replacement color blue premium aftermarket OEM PVC stainless steel waterproof moulding colour red premium tomato coloured aftermarket 3 hp sewage",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "amteria",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "db811af30d22f80bc419d43e",
            "sku": "OT5CFEW-524",
            "unit_of_measure": "litre",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "CO",
              "MX",
              "US"
            ],
            "supplier_rating": 2.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "1035f80c1ffd21d024dee18f8722b1025ab3e71b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "FDXEAL2B05",
        "_score": 1.9664418,
        "_source": {
          "product_id": "FDXEAL2B05",
          "title": "Water Pump premium",
          "description": "5 hp corrosion resistant waterproof color blue colour red stainless steel kit OEM face",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Cosmetics>Makeup>Face"
          ],
          "attributes": [
            {
              "attr_key": "mateira",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "ce45acca93beb05ef5c0b597",
            "sku": "FDXEAL2B05",
            "unit_of_measure": "fl oz",
            "category": "Cosmetics>Makeup>Face",
            "region_availability": [
              "BR",
              "US"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "fa481f701f3db1526e983d97f321b3278ea5449d",
          "duplicates": []
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HSBKD",
        "_score": 1.9664418,
        "_source": {
          "product_id": "HSBKD",
          "title": "Sewage Pump PVC",
          "description": "high-flow heavy duty heavy duty PVC tomato coloured low-noise high-flow high-flow color blue premium replacement air compressors ### $$ %% @@",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_szie",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "f889824c6f32842e9243908a",
            "sku": "HSBKD",
            "unit_of_measure": "pc",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "ES",
              "US"
            ],
            "supplier_rating": 5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4d562cbb5eee25c66aa40fcd9b3f2d630ccf422f"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "XIMTIM",
        "_score": 1.9664418,
        "_source": {
          "product_id": "XIMTIM",
          "title": "Sewage Pump premium",
          "description": "food-grade PVC stainless steel color blue kit colour red tomato coloured color blue",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "ovlt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "amteria",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "fe8129afe0c4b13a2975f4cd",
            "sku": "XIMTIM",
            "unit_of_measure": "kg",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "AR",
              "US"
            ],
            "supplier_rating": 4.9,
            "inventory_status": "low_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "25001ebdaae15084ce02553a1a56b9aa0daf459b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HOGCSRFNS",
        "_score": 1.9664418,
        "_source": {
          "product_id": "HOGCSRFNS",
          "title": "Sewaeg Pump OEM",
          "description": "color blue tomato colored heavy duty low-noise tomato colored polycarbonate tomato waterproof sewage pumps",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Sewage Pumps"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materai",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volatge",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "b50f3c6ebbdcb1f7baeab314",
            "sku": "HOGCSRFNS",
            "unit_of_measure": "oz",
            "category": "Industrial>Pumps>Sewage Pumps",
            "region_availability": [
              "US",
              "UK",
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "49492ceafd929f936cb71a6c59fb5c7e48f3ab51"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "0YvzlpoB7HjQJHKXkGpm",
        "_score": 1.9664418,
        "_source": {
          "product_id": null,
          "title": "Sewage Pump polycarbonate",
          "description": "replacement corrosion resistant 3 hp tomato stainless steel food-grade molding industrial grade molding",
          "vendor": "Cordillera Steel",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Hand Tools>Wrenches"
          ],
          "attributes": [
            {
              "attr_key": "cloour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d3a30293be88c40df225e520",
            "sku": null,
            "unit_of_measure": "pound",
            "category": "Tools>Hand Tools>Wrenches",
            "region_availability": [
              "US"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "d50db4b82d3e34492e59ac6fd544dd3d234ff5fe"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "XTBRSOYIV",
        "_score": 1.9664418,
        "_source": {
          "product_id": "XTBRSOYIV",
          "title": "Sewage Pump replacement",
          "description": "bulk pack aftermarket corrosion resistant economy aftermarket high-flow high-flow aftermarket tomato high-flow tomato colored color blue OEM color blue PVC abrasive kit abrasive color",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Tomato>Vegetables"
          ],
          "attributes": [
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "982d29d7f800f722c583e602",
            "sku": "XTBRSOYIV",
            "unit_of_measure": null,
            "category": "Food>Tomato>Vegetables",
            "region_availability": [
              "US"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "low_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4899ba91f00f12e17b8dff0be0df813e00c431bb"
        }
      }
    ]
  }
}
```

---

## 11. Vendor Boosting

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "function_score": {
      "query": { "match": { "title": "pump" } },
      "functions": [
        {
          "filter": { "terms": { "vendor": ["Weir Pumps","FlowTech Ltd","SupaSupply"] } },
          "weight": 2
        }
      ],
      "score_mode": "sum",
      "boost_mode": "multiply"
    }
  }
}
```

**Output:**
```
{
  "took": 3,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1884,
      "relation": "eq"
    },
    "max_score": 3.9328835,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "49LFHG1MJ",
        "_score": 3.9328835,
        "_source": {
          "product_id": "49LFHG1MJ",
          "title": "Water Pump PVC",
          "description": "tomato coloured OEM industrial grade industrial grade premium stainless steel low-noise replacement tomato tomato coloured aftermarket premium corrosion resistant industrial grade 3 hp polycarbonate economy industrial grade grinderz",
          "vendor": "FlowTech Ltd",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tool>Power>Grinderz"
          ],
          "attributes": [
            {
              "attr_key": "diameterm_m",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_plm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c98d7d71fd15011841285787",
            "sku": "49LFHG1MJ",
            "unit_of_measure": "Liters",
            "category": "Tool>Power>Grinderz",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "8fbaa9592f038c508b1350bfd9ecef0854b76092"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "FCTZMJY 311",
        "_score": 3.9328835,
        "_source": {
          "product_id": "FCTZMJY 311",
          "title": "Sewage Pump molding",
          "description": "tomato PVC premium economy premium moulding 5 hp tomato coloured tomato coloured heavy duty 5 hp industrial grade replacement industrial grade polycarbonate lubricants",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "58dd5afddac006b77fdb6ccb",
            "sku": "FCTZMJY 311",
            "unit_of_measure": "Kilogram",
            "category": "Chem>Lubricants",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 3.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "485ec899029d43463e2aa14f8e7df957e2043092"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "GA8Z16KQB",
        "_score": 3.9328835,
        "_source": {
          "product_id": "GA8Z16KQB",
          "title": "Water Pump atfermarket",
          "description": "abrasive high-flow 5 hp 3 hp economy color blue kit high-flow food-grade polycarbonate waterproof economy replacement color blue waterproof economy",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Tomato>Vegetables"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "idameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "47ece00cf176aa9bf63c9f08",
            "sku": "GA8Z16KQB",
            "unit_of_measure": "pc",
            "category": "Food>Tomato>Vegetables",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "19a04cc1130adc63f8d6237c23871b413c9a572b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "32TQVCHWW",
        "_score": 3.9328835,
        "_source": {
          "product_id": "32TQVCHWW",
          "title": "Water Pump replacement",
          "description": "waterproof 3 hp 3 hp PVC PVC OEM aftermarket PVC color blue replacement premium aftermarket 5 hp color blue",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "pack_siez",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "oclor",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c3a2b67bbeb7d63596e5628b",
            "sku": "32TQVCHWW",
            "unit_of_measure": "Litres",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "PE",
              "ES"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e4cb7df1aeb4a5ee8799bfa278dfd5f97dece18b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "HSBKD",
        "_score": 3.9328835,
        "_source": {
          "product_id": "HSBKD",
          "title": "Sewage Pump PVC",
          "description": "high-flow heavy duty heavy duty PVC tomato coloured low-noise high-flow high-flow color blue premium replacement air compressors ### $$ %% @@",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_szie",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "f889824c6f32842e9243908a",
            "sku": "HSBKD",
            "unit_of_measure": "pc",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "ES",
              "US"
            ],
            "supplier_rating": 5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4d562cbb5eee25c66aa40fcd9b3f2d630ccf422f"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "Z533HD-744",
        "_score": 3.9328835,
        "_source": {
          "product_id": "Z533HD-744",
          "title": "Water Pump polycarbonate",
          "description": "premium colour red low-noise low-noise colour red tomato colored stainless steel PVC tomato coloured economy ### $$ %% @@",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "e89b10b43e83ee990bb65e95",
            "sku": "Z533HD-744",
            "unit_of_measure": "gallon",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "ES",
              "MX",
              "BR"
            ],
            "supplier_rating": 3.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "d48478e46edd3a0b009ce0a5165f708ce4768e58"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SUVV57XC",
        "_score": 3.9328835,
        "_source": {
          "product_id": "SUVV57XC",
          "title": "Sewage Pump premium",
          "description": "OEM molding low-noise tomato coloured kit industrial grade economy 3 hp stainless steel economy aftermarket tomato coloured molding premium abrasive ### $$ %% @@",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Sewage Pumps"
          ],
          "attributes": [
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "18a5e0a597d995efd037e3c2",
            "sku": "SUVV57XC",
            "unit_of_measure": "ml",
            "category": "Industrial>Pumps>Sewage Pumps",
            "region_availability": [
              "BR",
              "UK",
              "CR"
            ],
            "supplier_rating": 5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "a6e2f0ff82870eb61fef96d57c7decf98563ff5e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "XTBRSOYIV",
        "_score": 3.9328835,
        "_source": {
          "product_id": "XTBRSOYIV",
          "title": "Sewage Pump replacement",
          "description": "bulk pack aftermarket corrosion resistant economy aftermarket high-flow high-flow aftermarket tomato high-flow tomato colored color blue OEM color blue PVC abrasive kit abrasive color",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Tomato>Vegetables"
          ],
          "attributes": [
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "982d29d7f800f722c583e602",
            "sku": "XTBRSOYIV",
            "unit_of_measure": null,
            "category": "Food>Tomato>Vegetables",
            "region_availability": [
              "US"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "low_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4899ba91f00f12e17b8dff0be0df813e00c431bb"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8FXWK26",
        "_score": 3.9328835,
        "_source": {
          "product_id": "8FXWK26",
          "title": "Sewage Pump OEM",
          "description": "corrosion resistant OEM polycarbonate food-grade molding economy molding PVC economy lubricants",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diamteer",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "1b367c80718e9c3eeb0d2355",
            "sku": "8FXWK26",
            "unit_of_measure": "kg.",
            "category": "Chem>Lubricants",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 3.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "d5c2daaca652ffe63858a4db74fa991a2989503e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "LLPS4",
        "_score": 3.9328835,
        "_source": {
          "product_id": "LLPS4",
          "title": "Sewage Pump abrasive",
          "description": "OEM industrial grade bulk pack abrasive polycarbonate replacement replacement moulding premium moulding food-grade polycarbonate replacement sewage pumps",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pumps>Sewage Pumps"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "a6c696e73e1195495ab55aa5",
            "sku": "LLPS4",
            "unit_of_measure": "pc",
            "category": "Industrial>Pumps>Sewage Pumps",
            "region_availability": [
              "CL",
              "CO",
              "PE"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "low_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e100ae238a439f29bd0b76c9a8908ed92d78c71e"
        }
      }
    ]
  }
}
```

---


---

## 13. Procurement Persona Boosting

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "function_score": {
      "query": {
        "multi_match": {
          "query": "nitrile glove",
          "fields": ["title^4","description"]
        }
      },
      "functions": [
        { "filter": { "term": { "raw.inventory_status.keyword": "in_stock" } }, "weight": 2.5 },
        { "filter": { "term": { "raw.inventory_status.keyword": "low_stock" } }, "weight": 1.2 },
        {
          "filter": {
            "terms": { "attributes.attr_key": ["bulkpack","bulkapck","pack_size"] }
          },
          "weight": 1.7
        }
      ]
    }
  }
}
```

**Output:**
```
{
  "took": 1,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 1031,
      "relation": "eq"
    },
    "max_score": 122.074776,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "RUWP9JXI9B",
        "_score": 122.074776,
        "_source": {
          "product_id": "RUWP9JXI9B",
          "title": "Nitrile Glove s5 hp",
          "description": "moulding molding food-grade PVC moulding molding OEM PVC bulk pack",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "8d839d829a47e3363d407bf2",
            "sku": "RUWP9JXI9B",
            "unit_of_measure": "Kilogram",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3b08cb70ece8128f345bd0b161d67c2d50617619"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "0T02WKYCL",
        "_score": 28.634546,
        "_source": {
          "product_id": "0T02WKYCL",
          "title": "Nitrile Gloves economy",
          "description": "stainless steel high-flow kit moulding tomato coloured kit 3 hp replacement abrasive 5 hp polycarbonate abrasive moulding bulk pack bulk pack food-grade nitrile",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c303c6a0beb5e22d248b8581",
            "sku": "0T02WKYCL",
            "unit_of_measure": "L",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "CR",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "82ebc13bff1ce71361bb358d6f8d054e127cc215"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8U632",
        "_score": 28.634546,
        "_source": {
          "product_id": "8U632",
          "title": "Nitrile Gloves PVC",
          "description": "aftermarket food-grade bulk pack premium waterproof color blue bulk pack heavy duty heavy duty tomato abrasive premium bulk pack low-noise economy bulk pack nitril ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "3de0aebfc600d2ed9b5d0cc0",
            "sku": "8U632",
            "unit_of_measure": "lbs",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CR",
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f4ea861e2f1d4872aad6bcf6e55c81fd3448c8a6"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "L5TPYY",
        "_score": 28.634546,
        "_source": {
          "product_id": "L5TPYY",
          "title": "Nitrile Gloves abrasive",
          "description": "corrosion resistant kit waterproof bulk pack economy colour red colour red waterproof aftermarket abrasive abrasive 5 hp low-noise low-noise molding high-flow OEM premium",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "b4e61d397893657d8207e572",
            "sku": "L5TPYY",
            "unit_of_measure": null,
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "AR",
              "CR",
              "ES"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e4beee8b6952054e4c311411527bdc1b664e55da"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "DQZUBM0RMR",
        "_score": 28.634546,
        "_source": {
          "product_id": "DQZUBM0RMR",
          "title": "Nitrile Gloves polycarbonate",
          "description": "replacement high-flow food-grade bulk pack high-flow molding tomato colored heavy duty PVC premium high-flow tomato moulding premium industrial grade polycarbonate abrasive moulding respirators",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Masks>Respirators"
          ],
          "attributes": [
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "daimeter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2cc11ba5d5c5a1f1a3a1d2",
            "sku": "DQZUBM0RMR",
            "unit_of_measure": "fl oz",
            "category": "Safety>Masks>Respirators",
            "region_availability": [
              "ES",
              "US",
              "BR"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6678b09899789284ee9ae667c34fbac0b46ec4ad"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BPKZD85-283",
        "_score": 28.634546,
        "_source": {
          "product_id": "BPKZD85-283",
          "title": "Nitrile Gloves OEM",
          "description": "low-noise tomato coloured kit 3 hp color blue moulding tomato coloured corrosion resistant stainless steel stainless steel bulk pack molding abrasive stainless steel low-noise",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "amterial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f16b56aa4a023be36b79b4cd",
            "sku": "BPKZD85-283",
            "unit_of_measure": "oz",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6105e92fc89f5b2d292c6d82fd5a9823b73eb554"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "13DWW8DX 460",
        "_score": 28.634546,
        "_source": {
          "product_id": "13DWW8DX 460",
          "title": "Nitrile Gloves moulding",
          "description": "colour red tomato coloured corrosion resistant industrial grade kit tomato coloured tomato colored bulk pack bulk pack kit high-flow heavy duty",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bab80855737457282f045cbe",
            "sku": "13DWW8DX 460",
            "unit_of_measure": "kgs",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e6d1ad07c7281bfc5b24046af9cfb43bbb0098c0"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "P1BY6V",
        "_score": 28.634546,
        "_source": {
          "product_id": "P1BY6V",
          "title": "Nitrile Gloves waterproof",
          "description": "kit color blue stainless steel tomato coloured OEM polycarbonate tomato premium corrosion resistant PVC moulding kit economy",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f85b4154dfbbc00c0052a51a",
            "sku": "P1BY6V",
            "unit_of_measure": "Litres",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "735d555f5433b6a6930b3f134c52fa10721ebcb4"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "I0DSCJ1VO",
        "_score": 28.634546,
        "_source": {
          "product_id": "I0DSCJ1VO",
          "title": "Nitrile Gloves replacement",
          "description": "industrial grade OEM industrial grade OEM colour red kit OEM colour red tomato colored abrasive colour red molding waterproof air compressors",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "91e980608d1e2bcf37a01bac",
            "sku": "I0DSCJ1VO",
            "unit_of_measure": "lbs",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "96a056b91166daec80abf1d3b5adff4a49d8a360"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "4AKEF52",
        "_score": 28.634546,
        "_source": {
          "product_id": "4AKEF52",
          "title": "Nitrile Gloves polycarbonate",
          "description": "molding waterproof polycarbonate 5 hp tomato colored corrosion resistant color blue stainless steel 3 hp food-grade premium replacement corrosion resistant bulk pack waterproof tomato colored pipes",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "diaemter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "645d7320dfd033966ed02780",
            "sku": "4AKEF52",
            "unit_of_measure": "pcs",
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "ES",
              "PE"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "0400ead999a5c474393670da942d3e2bc0f34beb"
        }
      }
    ]
  }
}
```

---

## 14. Engineer Persona (Exact 3 HP Boosting)

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "function_score": {
      "query": {
        "bool": {
          "should": [
            {
              "multi_match": {
                "query": "3 hp sewage pump",
                "fields": ["title^4","description"],
                "fuzziness": "AUTO"
              }
            },
            {
              "nested": {
                "path": "attributes",
                "query": {
                  "bool": {
                    "must": [
                      { "terms": { "attributes.attr_key": ["hp","opwer_hp","power_hp"] } },
                      { "range": { "attributes.normalized_numeric": { "gte": 2.9, "lte": 3.1 } } }
                    ]
                  }
                }
              }
            }
          ]
        }
      },
      "functions": [
        {
          "filter": {
            "nested": {
              "path": "attributes",
              "query": {
                "bool": {
                  "must": [
                    { "terms": { "attributes.attr_key": ["hp","opwer_hp","power_hp"] } },
                    { "range": { "attributes.normalized_numeric": { "gte": 2.9, "lte": 3.1 } } }
                  ]
                }
              }
            }
          },
          "weight": 8
        }
      ]
    }
  }
}
```

**Output:**
```
{
  "took": 11,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 7274,
      "relation": "eq"
    },
    "max_score": 36.96251,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "Z50OZ8Y3XC",
        "_score": 36.96251,
        "_source": {
          "product_id": "Z50OZ8Y3XC",
          "title": "Sewage Pump 3 hp",
          "description": "5 hp aftermarket waterproof industrial grade heavy duty replacement PVC waterproof color blue tomato tomato colored bulk pack color blue molding kit bulk pack tomato colored bulk pack tomato color",
          "vendor": "Delat Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "cbec3986f6642412d8b4f5e5",
            "sku": "Z50OZ8Y3XC",
            "unit_of_measure": "lb",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "ES",
              "MX"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f6843320f99fa81b038d286ae3663e732c09a132"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "74424PI3V7",
        "_score": 36.96251,
        "_source": {
          "product_id": "74424PI3V7",
          "title": "Sewage Pump 3 hp",
          "description": "economy replacement heavy duty OEM molding PVC color blue 3 hp 3 hp high-flow tomato colored food-grade aftermarket",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Cosmetics>Makeup>Face"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2aa31658c13e77f771b501",
            "sku": "74424PI3V7",
            "unit_of_measure": "oz",
            "category": "Cosmetics>Makeup>Face",
            "region_availability": [
              "ES",
              "AR"
            ],
            "supplier_rating": 4.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "17414a0195db4797feb1b19cefb673ba604b3c91"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "6BOH5",
        "_score": 36.96251,
        "_source": {
          "product_id": "6BOH5",
          "title": "Sewage Pump 3 hp",
          "description": "polycarbonate tomato coloured PVC 5 hp stainless steel industrial grade OEM molding 3 hp molding moulding heavy duty heavy duty color blue tomato coloured industrial",
          "vendor": "Andina Euqip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d120f0a47fd153ce2383a339",
            "sku": "6BOH5",
            "unit_of_measure": "gal",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6de56d5f273013e69774b4045317ec3c0ef19973"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "V80J4",
        "_score": 36.96251,
        "_source": {
          "product_id": "V80J4",
          "title": "Sewage Pump 3 hp",
          "description": "waterproof aftermarket color blue tomato tomato tomato colored tomato economy tomato coloured high-flow high-flow replacement food-grade food-grade kit",
          "vendor": "FlowTech Ltd",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_szie",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "fd9549b31c1e8148691476ff",
            "sku": "V80J4",
            "unit_of_measure": "g",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CO",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "517e93bd375bd382c40a40417fdc7035f7bc4a7e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "KTWR7AG1",
        "_score": 36.96251,
        "_source": {
          "product_id": "KTWR7AG1",
          "title": "Sewage Pump 3 hp",
          "description": "color blue kit moulding moulding OEM moulding tomato colored high-flow replacement colour red color blue aftermarket 5 hp moulding PVC heavy duty molding nitril",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "82533d797fbbcb46b6ebf08f",
            "sku": "KTWR7AG1",
            "unit_of_measure": "kg.",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "AR",
              "MX",
              "CO"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e29c923ff19415954b65ded91f7bacf47d16cf2d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SQ70IWIO 446",
        "_score": 36.96251,
        "_source": {
          "product_id": "SQ70IWIO 446",
          "title": "Sewage Pump 3 hp",
          "description": "molding heavy duty kit aftermarket tomato OEM heavy duty OEM bulk pack aftermarket waterproof premium heavy duty kit high-flow abrasive kit lubricants",
          "vendor": "MegaTools",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "4f733598d22a064a78f1a8c5",
            "sku": "SQ70IWIO 446",
            "unit_of_measure": "lbs",
            "category": "Chem>Lubricants",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "low_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "748c9fbc5dc526af969ea90126fb1cfe8221a10b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "YovzlpoB7HjQJHKXkmt9",
        "_score": 36.96251,
        "_source": {
          "product_id": null,
          "title": "Sewage Pump 3 hp",
          "description": "3 hp tomato coloured corrosion resistant tomato colored color blue aftermarket moulding tomato colored",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tool>Power>Grinderz"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c8c93ba355ba7461139c3ca1",
            "sku": null,
            "unit_of_measure": "pcs",
            "category": "Tool>Power>Grinderz",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 3,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "260cd2e6a893a300b58da3db4c065adee2d96922"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8Y1TTV",
        "_score": 36.96251,
        "_source": {
          "product_id": "8Y1TTV",
          "title": "Sewage Pump 3 hp",
          "description": "tomato colored economy industrial grade industrial grade abrasive moulding bulk pack polycarbonate replacement premium molding replacement molding high-flow industrial grade tomato coloured aftermarket pvc",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>Pipes>PVC"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "0a876e45dfcc2fd3e0f7d20e",
            "sku": "8Y1TTV",
            "unit_of_measure": "KG",
            "category": "Plastics>Pipes>PVC",
            "region_availability": [
              "US",
              "CL"
            ],
            "supplier_rating": 2.5,
            "inventory_status": "low_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "7920dd1012bbf76ca59165e632355a80647d4951"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "3M77LIT",
        "_score": 36.96251,
        "_source": {
          "product_id": "3M77LIT",
          "title": "Sewage Pump 3 hp",
          "description": "aftermarket aftermarket color blue moulding OEM high-flow moulding stainless steel 3 hp stainless steel polycarbonate abrasive molding colour red molding abrasive",
          "vendor": "FlowTech Ltd",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Cables>Power Cords"
          ],
          "attributes": [
            {
              "attr_key": "bulpkack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "mateira",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d3921edb8442784fab0c666e",
            "sku": "3M77LIT",
            "unit_of_measure": "pc",
            "category": "Electrical>Cables>Power Cords",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "2fd7cbafaec1b7a0b40dcb51a3240dbaddf1fb36"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SJ0SWB_119",
        "_score": 34.277554,
        "_source": {
          "product_id": "SJ0SWB_119",
          "title": "Sewage Pump 5 hp 3 hp",
          "description": "colour red PVC OEM tomato bulk pack kit economy colour red economy polycarbonate",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5f4e5b17e6b2099ea015ced1",
            "sku": "SJ0SWB_119",
            "unit_of_measure": "kg.",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CR",
              "MX"
            ],
            "supplier_rating": 4.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4aa7e689fec1e51daa39155f8101efa645dc1578"
        }
      }
    ]
  }
}
```

---

## 15. Tomato Disambiguation (Food vs Makeup)

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "bool": {
      "must": { "match": {"title": "tomato"} },
      "should": [
        { "term": { "categories": { "value": "Food>Vegetables", "boost": 3 } } },
        { "term": { "categories": { "value": "Makeup>Face>Tomato color", "boost": 0.1 } } }
      ]
    }
  }
}
```

**Output:**
```
{
  "took": 2,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 2159,
      "relation": "eq"
    },
    "max_score": 2.2621157,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "JYK4ICZ",
        "_score": 2.2621157,
        "_source": {
          "product_id": "JYK4ICZ",
          "title": "Respirator Mask tomato colored tomato coloured",
          "description": "colour red tomato colored replacement OEM premium aftermarket color blue tomato colored 3 hp OEM kit aftermarket stainless steel color blue tomato color",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "68eec497146dd3aab4b9d989",
            "sku": "JYK4ICZ",
            "unit_of_measure": "oz",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "CO",
              "BR"
            ],
            "supplier_rating": 4.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "2304a910098eb60b50394aad83edee360f8ad155"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "7896YI1SC6",
        "_score": 2.2621157,
        "_source": {
          "product_id": "7896YI1SC6",
          "title": "Respirator aMsk tomato colored premium tomato",
          "description": "polycarbonate polycarbonate kit aftermarket kit polycarbonate colour red abrasive heavy duty PVC color blue PVC aftermarket tomato coloured",
          "vendor": "Global Bearings",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "coluor",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "6f8a2352a61df11879c5a26e",
            "sku": "7896YI1SC6",
            "unit_of_measure": "Liters",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "CO",
              "AR"
            ],
            "supplier_rating": 3,
            "inventory_status": "low_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "084647adb2da69646096b2a3674e6fdafe11d38c"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "13W2SV",
        "_score": 2.2387443,
        "_source": {
          "product_id": "13W2SV",
          "title": "tomato",
          "description": "economy polycarbonate polycarbonate heavy duty low-noise aftermarket moulding heavy duty stainless steel bulk pack 3 hp tomato coloured",
          "vendor": "MegaTools",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "cloor",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bf2a596de6852d7badc9ed20",
            "sku": "13W2SV",
            "unit_of_measure": "kg",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "AR",
              "ES"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "low_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6c0b108e5ee061c598cf532373dc1914d9cd621c"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "NXULSMBH",
        "_score": 2.2387443,
        "_source": {
          "product_id": "NXULSMBH",
          "title": "tomato",
          "description": "5 hp stainless steel tomato molding colour red premium waterproof moulding",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "matreia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "folwlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "84c5f7875e4b1ef3678e38d0",
            "sku": "NXULSMBH",
            "unit_of_measure": "kgs",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "MX",
              "US",
              "BR"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "98f9babb0915b394928f2e7532c728d43a44ac67"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "3W8OUF8U5",
        "_score": 2.2387443,
        "_source": {
          "product_id": "3W8OUF8U5",
          "title": "tomato",
          "description": "abrasive stainless steel PVC 3 hp kit heavy duty corrosion resistant aftermarket polycarbonate heavy duty heavy duty tomato colour red low-noise tomato molding low-noise economy",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "folw_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "0d51ef0a9b7a0f357908d928",
            "sku": "3W8OUF8U5",
            "unit_of_measure": "kg",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "CL",
              "PE"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "0af8f06bf477d955471b24247432fd3c01930bcf"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SR4K8",
        "_score": 2.2387443,
        "_source": {
          "product_id": "SR4K8",
          "title": "tomato",
          "description": "polycarbonate PVC industrial grade OEM 3 hp low-noise industrial grade premium tomato coloured corrosion resistant color blue tomato",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f6ebe1c0a6e86e82d8e89ba3",
            "sku": "SR4K8",
            "unit_of_measure": "cc",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "CR",
              "ES",
              "AR"
            ],
            "supplier_rating": 3.1,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4b6fa822a98f83df3149138f64c3cda829c787e5"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "IO7X4HXT00",
        "_score": 2.2387443,
        "_source": {
          "product_id": "IO7X4HXT00",
          "title": "tomato",
          "description": "food-grade OEM kit high-flow stainless steel moulding 5 hp moulding economy aftermarket tomato ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "39d65d6fcaae5a0e6f9dc4ec",
            "sku": "IO7X4HXT00",
            "unit_of_measure": "Grams",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 4.1,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "1d705dbecc836a3ebb22681344acc5d21a60211a"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "D4ZW4TCF6B",
        "_score": 2.2387443,
        "_source": {
          "product_id": "D4ZW4TCF6B",
          "title": "tomato",
          "description": "heavy duty tomato coloured PVC 3 hp waterproof high-flow waterproof high-flow bulk pack bulk pack moulding polycarbonate tomato",
          "vendor": "Nordic Compressors",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "6359243623007e69e02a67f4",
            "sku": "D4ZW4TCF6B",
            "unit_of_measure": "kg.",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "UK"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "1a9187c9696d6fabbddc9874323d1e5042b84f42"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "N69OIZ05A",
        "_score": 2.2387443,
        "_source": {
          "product_id": "N69OIZ05A",
          "title": "tomato",
          "description": "replacement PVC heavy duty food-grade food-grade tomato heavy duty colour red",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "lfowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            }
          ],
          "raw": {
            "_id": "30b34c6bdb562df3a53dde99",
            "sku": "N69OIZ05A",
            "unit_of_measure": "cc",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "low_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "708817f7d8542df860a9b6e094fb1f4abecc03be"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "34DVLJ3XW",
        "_score": 2.2387443,
        "_source": {
          "product_id": "34DVLJ3XW",
          "title": "tomato",
          "description": "polycarbonate polycarbonate kit heavy duty molding waterproof polycarbonate premium industrial grade stainless steel tomato tomato coloured moulding tomato ### $$ %% @@",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Vegetables>Tomato"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "lfowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "power_ph",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            }
          ],
          "raw": {
            "_id": "881e70d2dee1f22345dda783",
            "sku": "34DVLJ3XW",
            "unit_of_measure": "pc",
            "category": "Food>Vegetables>Tomato",
            "region_availability": [
              "AR",
              "US",
              "ES"
            ],
            "supplier_rating": 2.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "fc9397b1bf8d241d0c774d1132731463812ef067"
        }
      }
    ]
  }
}
```

---

## 16. Zero-Results Fallback (OR + Fuzzy)

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "3 hp sewage pump weir",
      "fields": ["title^4","description","attributes.attr_value^3"],
      "fuzziness": "AUTO",
      "operator": "or"
    }
  }
}
```

**Output:**
```
{
  "took": 6,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 7274,
      "relation": "eq"
    },
    "max_score": 36.96251,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "Z50OZ8Y3XC",
        "_score": 36.96251,
        "_source": {
          "product_id": "Z50OZ8Y3XC",
          "title": "Sewage Pump 3 hp",
          "description": "5 hp aftermarket waterproof industrial grade heavy duty replacement PVC waterproof color blue tomato tomato colored bulk pack color blue molding kit bulk pack tomato colored bulk pack tomato color",
          "vendor": "Delat Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "cbec3986f6642412d8b4f5e5",
            "sku": "Z50OZ8Y3XC",
            "unit_of_measure": "lb",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "ES",
              "MX"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f6843320f99fa81b038d286ae3663e732c09a132"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "74424PI3V7",
        "_score": 36.96251,
        "_source": {
          "product_id": "74424PI3V7",
          "title": "Sewage Pump 3 hp",
          "description": "economy replacement heavy duty OEM molding PVC color blue 3 hp 3 hp high-flow tomato colored food-grade aftermarket",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Cosmetics>Makeup>Face"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2aa31658c13e77f771b501",
            "sku": "74424PI3V7",
            "unit_of_measure": "oz",
            "category": "Cosmetics>Makeup>Face",
            "region_availability": [
              "ES",
              "AR"
            ],
            "supplier_rating": 4.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "17414a0195db4797feb1b19cefb673ba604b3c91"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "6BOH5",
        "_score": 36.96251,
        "_source": {
          "product_id": "6BOH5",
          "title": "Sewage Pump 3 hp",
          "description": "polycarbonate tomato coloured PVC 5 hp stainless steel industrial grade OEM molding 3 hp molding moulding heavy duty heavy duty color blue tomato coloured industrial",
          "vendor": "Andina Euqip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d120f0a47fd153ce2383a339",
            "sku": "6BOH5",
            "unit_of_measure": "gal",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CR"
            ],
            "supplier_rating": 3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6de56d5f273013e69774b4045317ec3c0ef19973"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "V80J4",
        "_score": 36.96251,
        "_source": {
          "product_id": "V80J4",
          "title": "Sewage Pump 3 hp",
          "description": "waterproof aftermarket color blue tomato tomato tomato colored tomato economy tomato coloured high-flow high-flow replacement food-grade food-grade kit",
          "vendor": "FlowTech Ltd",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_szie",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "fd9549b31c1e8148691476ff",
            "sku": "V80J4",
            "unit_of_measure": "g",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CO",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "517e93bd375bd382c40a40417fdc7035f7bc4a7e"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "KTWR7AG1",
        "_score": 36.96251,
        "_source": {
          "product_id": "KTWR7AG1",
          "title": "Sewage Pump 3 hp",
          "description": "color blue kit moulding moulding OEM moulding tomato colored high-flow replacement colour red color blue aftermarket 5 hp moulding PVC heavy duty molding nitril",
          "vendor": "SupaSupply",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "82533d797fbbcb46b6ebf08f",
            "sku": "KTWR7AG1",
            "unit_of_measure": "kg.",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "AR",
              "MX",
              "CO"
            ],
            "supplier_rating": 4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e29c923ff19415954b65ded91f7bacf47d16cf2d"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SQ70IWIO 446",
        "_score": 36.96251,
        "_source": {
          "product_id": "SQ70IWIO 446",
          "title": "Sewage Pump 3 hp",
          "description": "molding heavy duty kit aftermarket tomato OEM heavy duty OEM bulk pack aftermarket waterproof premium heavy duty kit high-flow abrasive kit lubricants",
          "vendor": "MegaTools",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "4f733598d22a064a78f1a8c5",
            "sku": "SQ70IWIO 446",
            "unit_of_measure": "lbs",
            "category": "Chem>Lubricants",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "low_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "748c9fbc5dc526af969ea90126fb1cfe8221a10b"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "YovzlpoB7HjQJHKXkmt9",
        "_score": 36.96251,
        "_source": {
          "product_id": null,
          "title": "Sewage Pump 3 hp",
          "description": "3 hp tomato coloured corrosion resistant tomato colored color blue aftermarket moulding tomato colored",
          "vendor": "Southern Plastics",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tool>Power>Grinderz"
          ],
          "attributes": [
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c8c93ba355ba7461139c3ca1",
            "sku": null,
            "unit_of_measure": "pcs",
            "category": "Tool>Power>Grinderz",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 3,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "260cd2e6a893a300b58da3db4c065adee2d96922"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8Y1TTV",
        "_score": 36.96251,
        "_source": {
          "product_id": "8Y1TTV",
          "title": "Sewage Pump 3 hp",
          "description": "tomato colored economy industrial grade industrial grade abrasive moulding bulk pack polycarbonate replacement premium molding replacement molding high-flow industrial grade tomato coloured aftermarket pvc",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>Pipes>PVC"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "0a876e45dfcc2fd3e0f7d20e",
            "sku": "8Y1TTV",
            "unit_of_measure": "KG",
            "category": "Plastics>Pipes>PVC",
            "region_availability": [
              "US",
              "CL"
            ],
            "supplier_rating": 2.5,
            "inventory_status": "low_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "7920dd1012bbf76ca59165e632355a80647d4951"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "3M77LIT",
        "_score": 36.96251,
        "_source": {
          "product_id": "3M77LIT",
          "title": "Sewage Pump 3 hp",
          "description": "aftermarket aftermarket color blue moulding OEM high-flow moulding stainless steel 3 hp stainless steel polycarbonate abrasive molding colour red molding abrasive",
          "vendor": "FlowTech Ltd",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Cables>Power Cords"
          ],
          "attributes": [
            {
              "attr_key": "bulpkack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "mateira",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "d3921edb8442784fab0c666e",
            "sku": "3M77LIT",
            "unit_of_measure": "pc",
            "category": "Electrical>Cables>Power Cords",
            "region_availability": [
              "BR"
            ],
            "supplier_rating": 2.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "2fd7cbafaec1b7a0b40dcb51a3240dbaddf1fb36"
        }
      },
      {
        "_index": "lilo_products",
        "_id": "SJ0SWB_119",
        "_score": 34.277554,
        "_source": {
          "product_id": "SJ0SWB_119",
          "title": "Sewage Pump 5 hp 3 hp",
          "description": "colour red PVC OEM tomato bulk pack kit economy colour red economy polycarbonate",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "notes",
              "attr_value": "Grade A",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5f4e5b17e6b2099ea015ced1",
            "sku": "SJ0SWB_119",
            "unit_of_measure": "kg.",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CR",
              "MX"
            ],
            "supplier_rating": 4.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "4aa7e689fec1e51daa39155f8101efa645dc1578"
        }
      }
    ]
  }
}```

---

##  17. Rescore Top 100 by HP Match

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "3 hp pump",
      "fields": ["title^4","description"]
    }
  },
  "rescore": {
    "window_size": 100,
    "query": {
      "rescore_query": {
        "nested": {
          "path": "attributes",
          "query": {
            "bool": {
              "must": [
                { "terms": { "attributes.attr_key": ["hp","opwer_hp"] } },
                { "range": { "attributes.normalized_numeric": { "gte": 2.9, "lte": 3.1 } } }
              ]
            }
          }
        }
      },
      "query_weight": 1,
      "rescore_query_weight": 4
    }
  }
}
```

**Output:**
```
POST /lilo_products/_search
{
  "query": {
    "multi_match": {
      "query": "3 hp pump",
      "fields": ["title^4","description"]
    }
  },
  "rescore": {
    "window_size": 100,
    "query": {
      "rescore_query": {
        "nested": {
          "path": "attributes",
          "query": {
            "bool": {
              "must": [
                { "terms": { "attributes.attr_key": ["hp","opwer_hp"] } },
                { "range": { "attributes.normalized_numeric": { "gte": 2.9, "lte": 3.1 } } }
              ]
            }
          }
        }
      },
      "query_weight": 1,
      "rescore_query_weight": 4
    }
  }
}```

---

## 18. Aggregations — Top Vendors & Categories

**Query:**
```json
POST /lilo_products/_search
{
  "size": 0,
  "aggs": {
    "top_vendors": { "terms": { "field": "vendor", "size": 10 } },
    "top_categories": { "terms": { "field": "categories", "size": 10 } }
  }
}
```

**Output:**
```
{
  "took": 6,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 9722,
      "relation": "eq"
    },
    "max_score": null,
    "hits": []
  },
  "aggregations": {
    "top_vendors": {
      "doc_count_error_upper_bound": 0,
      "sum_other_doc_count": 4155,
      "buckets": [
        {
          "key": "SupaSupply",
          "doc_count": 597
        },
        {
          "key": "FlowTech Ltd",
          "doc_count": 577
        },
        {
          "key": "Andina Equip",
          "doc_count": 565
        },
        {
          "key": "Weir Pumps",
          "doc_count": 556
        },
        {
          "key": "MegaTools",
          "doc_count": 555
        },
        {
          "key": "Southern Plastics",
          "doc_count": 549
        },
        {
          "key": "Acme Industrial",
          "doc_count": 544
        },
        {
          "key": "Global Bearings",
          "doc_count": 543
        },
        {
          "key": "Omega Filters",
          "doc_count": 541
        },
        {
          "key": "Prime Lubricants",
          "doc_count": 540
        }
      ]
    },
    "top_categories": {
      "doc_count_error_upper_bound": 0,
      "sum_other_doc_count": 4848,
      "buckets": [
        {
          "key": "Food>Vegetables>Tomato",
          "doc_count": 572
        },
        {
          "key": "Cosmetics>Makeup>Face",
          "doc_count": 523
        },
        {
          "key": "Makeup>Face>Tomato color",
          "doc_count": 487
        },
        {
          "key": "Tool>Power>Grinderz",
          "doc_count": 485
        },
        {
          "key": "Industrial>Pumps>Water Pumps",
          "doc_count": 480
        },
        {
          "key": "Industrial>>Pumps>Water",
          "doc_count": 472
        },
        {
          "key": "Plastics>Pipes>PVC",
          "doc_count": 466
        },
        {
          "key": "Safety>Masks>Respirators",
          "doc_count": 464
        },
        {
          "key": "Chem>Lubricants",
          "doc_count": 463
        },
        {
          "key": "Industrial>Compressors>Air Compressors",
          "doc_count": 462
        }
      ]
    }
  }
}```

---

## 19. Sort by Price

**Query:**
```json
POST /lilo_products/_search
{
  "query": {
    "bool": {
      "must": { "match": {"title": "bulk nails"} },
      "filter": [
        { "term": { "raw.inventory_status.keyword": "in_stock" } }
      ]
    }
  },
  "sort": [
    { "price": { "order": "asc", "missing": "_last" } }
  ]
}
```

**Output:**
```
{
  "took": 7,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 452,
      "relation": "eq"
    },
    "max_score": null,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "DEZH0CD8A2",
        "_score": null,
        "_source": {
          "product_id": "DEZH0CD8A2",
          "title": "Respirator Mask bulk pack",
          "description": "moulding colour red kit tomato aftermarket high-flow abrasive aftermarket 5 hp",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Electrical>Power Cords>Cables"
          ],
          "attributes": [
            {
              "attr_key": "idam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "after market",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "2543417acede02c3219311bb",
            "sku": "DEZH0CD8A2",
            "unit_of_measure": "pound",
            "category": "Electrical>Power Cords>Cables",
            "region_availability": [
              "CR",
              "MX",
              "AR"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "902e9cb53ba6007dffbebb8439e5eb8958c13931"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "F6T3KT3Z7F",
        "_score": null,
        "_source": {
          "product_id": "F6T3KT3Z7F",
          "title": "Power Cord bulk pack replacement tomato",
          "description": "5 hp tomato coloured color blue tomato tomato colored aftermarket replacement high-flow bulk pack color blue economy PVC heavy duty tomato coloured replacement molding molding nitril",
          "vendor": "Cordillera Steel",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpakc",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "2e79142a8fde1a646ef013e7",
            "sku": "F6T3KT3Z7F",
            "unit_of_measure": "gallon",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "MX",
              "US"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "02b675011310216fcd736eb458e411256f03bd7d"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "41RD9B",
        "_score": null,
        "_source": {
          "product_id": "41RD9B",
          "title": "Industrial Lubricant 5 hp premium bulk pack",
          "description": "waterproof waterproof stainless steel heavy duty abrasive high-flow stainless steel food-grade 3 hp",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Food>Tomato>Vegetables"
          ],
          "attributes": [
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "3d86e2872408edeb277a0ff7",
            "sku": "41RD9B",
            "unit_of_measure": "units",
            "category": "Food>Tomato>Vegetables",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "a765099f1df25de0882e7d948733fda2da5ab2d8"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "MDPEJAEA",
        "_score": null,
        "_source": {
          "product_id": "MDPEJAEA",
          "title": "Angle Grinder PVC bulk pack",
          "description": "corrosion resistant corrosion resistant premium tomato coloured corrosion resistant high-flow stainless steel kit aftermarket color blue premium 5 hp food-grade aftermarket food-grade face",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Cosmetics>Makeup>Face"
          ],
          "attributes": [
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltgae",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "1fd6fee4101eb106707ab5c9",
            "sku": "MDPEJAEA",
            "unit_of_measure": "cc",
            "category": "Cosmetics>Makeup>Face",
            "region_availability": [
              "US"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "half-dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "a345cd3d0f47b0c1b8af094a03ff1be4925456a5"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "03IVHCVE",
        "_score": null,
        "_source": {
          "product_id": "03IVHCVE",
          "title": "Air Compressor bulk pack",
          "description": "low-noise 5 hp premium economy bulk pack kit heavy duty replacement tomato coloured high-flow stainless steel polycarbonate corrosion resistant low-noise molding lubricants",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chem>Lubricants"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "800e209312e3101f5bcb24d4",
            "sku": "03IVHCVE",
            "unit_of_measure": "Grams",
            "category": "Chem>Lubricants",
            "region_availability": [
              "CR",
              "CO",
              "AR"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "336ff752a96195d5ea57a1d34f9bc03eae742917"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "MIYEXU",
        "_score": null,
        "_source": {
          "product_id": "MIYEXU",
          "title": "Respirator Mask bulk pack premium color",
          "description": "bulk pack stainless steel abrasive food-grade color blue premium economy molding bulk pack",
          "vendor": "Weir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Compressors>Air Compressors"
          ],
          "attributes": [
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "846914d2bb93d8a2727d5105",
            "sku": "MIYEXU",
            "unit_of_measure": "gal",
            "category": "Industrial>Compressors>Air Compressors",
            "region_availability": [
              "CL",
              "US",
              "MX"
            ],
            "supplier_rating": 3.9,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "b1a404f28155130158f4553c43289cdf1318f478"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "KC9Q97XX4",
        "_score": null,
        "_source": {
          "product_id": "KC9Q97XX4",
          "title": "PVC Pipe bulk pack stainless steel",
          "description": "stainless steel kit 3 hp OEM OEM bulk pack colour red OEM stainless steel food-grade replacement molding",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Tools>Power Tools>Grinders"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "powerh_p",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "amteria",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "OEM equiv.",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "c2d51cc78a55afd0cb4a7fe3",
            "sku": "KC9Q97XX4",
            "unit_of_measure": "KG",
            "category": "Tools>Power Tools>Grinders",
            "region_availability": [
              "AR",
              "PE",
              "CL"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "24 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "986cb50007295d19d5ff58e71ae4568a76acc744"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "MD0B04ZLT",
        "_score": null,
        "_source": {
          "product_id": "MD0B04ZLT",
          "title": "Angle Grinder premium 5 hp bulk pack",
          "description": "heavy duty heavy duty OEM premium abrasive stainless steel industrial grade stainless steel premium high-flow polycarbonate OEM industrial grade tomato coloured face",
          "vendor": "United Fasteners",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Cosmetics>Makeup>Face"
          ],
          "attributes": [
            {
              "attr_key": "flow_rate_lmp",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "4f7f2a7b03dfe996b5b64f4e",
            "sku": "MD0B04ZLT",
            "unit_of_measure": "pc",
            "category": "Cosmetics>Makeup>Face",
            "region_availability": [
              "UK",
              "CR",
              "CL"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "8e4af7e918c529d77b97856f80008d982a01de90"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "4C32KTB",
        "_score": null,
        "_source": {
          "product_id": "4C32KTB",
          "title": "Angle Grinder bulk pack abrasive",
          "description": "aftermarket premium corrosion resistant industrial grade bulk pack corrosion resistant high-flow color blue economy bulk pack premium heavy duty waterproof OEM polycarbonate tomato color",
          "vendor": "Prime Lubricants",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Makeup>Face>Tomato color"
          ],
          "attributes": [
            {
              "attr_key": "colour",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "color",
              "attr_value": "red",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "grade-a",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bcd97096664e69326fe56ae7",
            "sku": "4C32KTB",
            "unit_of_measure": "Liters",
            "category": "Makeup>Face>Tomato color",
            "region_availability": [
              "PE"
            ],
            "supplier_rating": 3.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6be8793b520f26733558d0ecbd9fcadde02b7216"
        },
        "sort": [
          "Infinity"
        ]
      },
      {
        "_index": "lilo_products",
        "_id": "VAJEPE 751",
        "_score": null,
        "_source": {
          "product_id": "VAJEPE 751",
          "title": "Sewage Pump bulk pack tomato coloured",
          "description": "industrial grade stainless steel polycarbonate 3 hp tomato corrosion resistant low-noise kit heavy duty industrial grade high-flow moulding molding 3 hp economy high-flow 5 hp ### $$ %% @@",
          "vendor": "eWir Pumps",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>Pipes>PVC"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            }
          ],
          "raw": {
            "_id": "a8f5631d7aa90c3291c33d52",
            "sku": "VAJEPE 751",
            "unit_of_measure": "fl oz",
            "category": "Plastics>Pipes>PVC",
            "region_availability": [
              "CO",
              "US",
              "BR"
            ],
            "supplier_rating": 3.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "98e9bcea509bdb2f85ffa689c16be9123951c4ac"
        },
        "sort": [
          "Infinity"
        ]
      }
    ]
  }
}
```

---

## 20. Collapse Duplicates Using Fingerprint

**Query:**
```json
POST /lilo_products/_search
{
  "query": { "match": { "title": "nitrile glove" } },
  "collapse": { "field": "_fingerprint.keyword" }
}
```

**Output:**
```
{
  "took": 23,
  "timed_out": false,
  "_shards": {
    "total": 1,
    "successful": 1,
    "skipped": 0,
    "failed": 0
  },
  "hits": {
    "total": {
      "value": 890,
      "relation": "eq"
    },
    "max_score": 12.207478,
    "hits": [
      {
        "_index": "lilo_products",
        "_id": "RUWP9JXI9B",
        "_score": 12.207478,
        "_source": {
          "product_id": "RUWP9JXI9B",
          "title": "Nitrile Glove s5 hp",
          "description": "moulding molding food-grade PVC moulding molding OEM PVC bulk pack",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "8d839d829a47e3363d407bf2",
            "sku": "RUWP9JXI9B",
            "unit_of_measure": "Kilogram",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "CL"
            ],
            "supplier_rating": 3.8,
            "inventory_status": "in_stock",
            "bulk_pack_size": "12 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3b08cb70ece8128f345bd0b161d67c2d50617619"
        },
        "fields": {
          "_fingerprint.keyword": [
            "3b08cb70ece8128f345bd0b161d67c2d50617619"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "0T02WKYCL",
        "_score": 2.8634546,
        "_source": {
          "product_id": "0T02WKYCL",
          "title": "Nitrile Gloves economy",
          "description": "stainless steel high-flow kit moulding tomato coloured kit 3 hp replacement abrasive 5 hp polycarbonate abrasive moulding bulk pack bulk pack food-grade nitrile",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "material",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c303c6a0beb5e22d248b8581",
            "sku": "0T02WKYCL",
            "unit_of_measure": "L",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "CR",
              "BR"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "82ebc13bff1ce71361bb358d6f8d054e127cc215"
        },
        "fields": {
          "_fingerprint.keyword": [
            "82ebc13bff1ce71361bb358d6f8d054e127cc215"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "8U632",
        "_score": 2.8634546,
        "_source": {
          "product_id": "8U632",
          "title": "Nitrile Gloves PVC",
          "description": "aftermarket food-grade bulk pack premium waterproof color blue bulk pack heavy duty heavy duty tomato abrasive premium bulk pack low-noise economy bulk pack nitril ### $$ %% @@",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Glove>Nitril"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "3de0aebfc600d2ed9b5d0cc0",
            "sku": "8U632",
            "unit_of_measure": "lbs",
            "category": "Safety>Glove>Nitril",
            "region_availability": [
              "CR",
              "ES"
            ],
            "supplier_rating": 3.6,
            "inventory_status": "in_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "f4ea861e2f1d4872aad6bcf6e55c81fd3448c8a6"
        },
        "fields": {
          "_fingerprint.keyword": [
            "f4ea861e2f1d4872aad6bcf6e55c81fd3448c8a6"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "2K2VVOOFI",
        "_score": 2.8634546,
        "_source": {
          "product_id": "2K2VVOOFI",
          "title": "Nitrile Gloves waterproof",
          "description": "aftermarket OEM color blue molding abrasive OEM premium OEM kit ### $$ %% @@",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Gloves>Nitrile"
          ],
          "attributes": [
            {
              "attr_key": "power_hp",
              "attr_value": "3 HP",
              "normalized_numeric": 2237.0996147468104,
              "normalized_unit": "kilogram * meter ** 2 / second ** 3"
            },
            {
              "attr_key": "bulkpcak",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "votl",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "5f15757013a0cd6aa9a2c44e",
            "sku": "2K2VVOOFI",
            "unit_of_measure": "units",
            "category": "Safety>Gloves>Nitrile",
            "region_availability": [
              "AR",
              "ES",
              "CR"
            ],
            "supplier_rating": 4.2,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": "100 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "3f98b7c76bd8852f85ae4b1f637381b883ad63cc"
        },
        "fields": {
          "_fingerprint.keyword": [
            "3f98b7c76bd8852f85ae4b1f637381b883ad63cc"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "L5TPYY",
        "_score": 2.8634546,
        "_source": {
          "product_id": "L5TPYY",
          "title": "Nitrile Gloves abrasive",
          "description": "corrosion resistant kit waterproof bulk pack economy colour red colour red waterproof aftermarket abrasive abrasive 5 hp low-noise low-noise molding high-flow OEM premium",
          "vendor": "Acme Industrial",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "flowlpm",
              "attr_value": "120 LPM",
              "normalized_numeric": 120,
              "normalized_unit": "lpm"
            },
            {
              "attr_key": "materia",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "b4e61d397893657d8207e572",
            "sku": "L5TPYY",
            "unit_of_measure": null,
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "AR",
              "CR",
              "ES"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "50 pcs"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e4beee8b6952054e4c311411527bdc1b664e55da"
        },
        "fields": {
          "_fingerprint.keyword": [
            "e4beee8b6952054e4c311411527bdc1b664e55da"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "DQZUBM0RMR",
        "_score": 2.8634546,
        "_source": {
          "product_id": "DQZUBM0RMR",
          "title": "Nitrile Gloves polycarbonate",
          "description": "replacement high-flow food-grade bulk pack high-flow molding tomato colored heavy duty PVC premium high-flow tomato moulding premium industrial grade polycarbonate abrasive moulding respirators",
          "vendor": "Bravo Chemicals",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Safety>Masks>Respirators"
          ],
          "attributes": [
            {
              "attr_key": "daim_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "diameter_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "daimeter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "diam_mm",
              "attr_value": "50",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "notes",
              "attr_value": "bulk-pack",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bd2cc11ba5d5c5a1f1a3a1d2",
            "sku": "DQZUBM0RMR",
            "unit_of_measure": "fl oz",
            "category": "Safety>Masks>Respirators",
            "region_availability": [
              "ES",
              "US",
              "BR"
            ],
            "supplier_rating": 4.3,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6678b09899789284ee9ae667c34fbac0b46ec4ad"
        },
        "fields": {
          "_fingerprint.keyword": [
            "6678b09899789284ee9ae667c34fbac0b46ec4ad"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "BPKZD85-283",
        "_score": 2.8634546,
        "_source": {
          "product_id": "BPKZD85-283",
          "title": "Nitrile Gloves OEM",
          "description": "low-noise tomato coloured kit 3 hp color blue moulding tomato coloured corrosion resistant stainless steel stainless steel bulk pack molding abrasive stainless steel low-noise",
          "vendor": "Delta Valves",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Chemicals>Lubricants>Industrial"
          ],
          "attributes": [
            {
              "attr_key": "diameter",
              "attr_value": "50 mm",
              "normalized_numeric": 50,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "amterial",
              "attr_value": "PVC",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f16b56aa4a023be36b79b4cd",
            "sku": "BPKZD85-283",
            "unit_of_measure": "oz",
            "category": "Chemicals>Lubricants>Industrial",
            "region_availability": [
              "CO"
            ],
            "supplier_rating": 3.4,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "6105e92fc89f5b2d292c6d82fd5a9823b73eb554"
        },
        "fields": {
          "_fingerprint.keyword": [
            "6105e92fc89f5b2d292c6d82fd5a9823b73eb554"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "LAUSKKHSAL",
        "_score": 2.8634546,
        "_source": {
          "product_id": "LAUSKKHSAL",
          "title": "Nitrile Gloves OEM",
          "description": "OEM high-flow tomato coloured heavy duty abrasive polycarbonate moulding moulding waterproof PVC corrosion resistant tomato coloured color blue kit molding polycarbonate high-flow polycarbonate",
          "vendor": "Omega Filters",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Plastics>PVC>Pipes"
          ],
          "attributes": [
            {
              "attr_key": "voltage",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "volt",
              "attr_value": "220",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "voltgae",
              "attr_value": "220V",
              "normalized_numeric": 220,
              "normalized_unit": "v"
            }
          ],
          "raw": {
            "_id": "c079c46d07f1d59d735a40fc",
            "sku": "LAUSKKHSAL",
            "unit_of_measure": "g",
            "category": "Plastics>PVC>Pipes",
            "region_availability": [
              "CL",
              "ES"
            ],
            "supplier_rating": 5,
            "inventory_status": "out_of_stock",
            "bulk_pack_size": null
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "23088391eabe7901beddd90cdf28fb476bbfdc8a"
        },
        "fields": {
          "_fingerprint.keyword": [
            "23088391eabe7901beddd90cdf28fb476bbfdc8a"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "13DWW8DX 460",
        "_score": 2.8634546,
        "_source": {
          "product_id": "13DWW8DX 460",
          "title": "Nitrile Gloves moulding",
          "description": "colour red tomato coloured corrosion resistant industrial grade kit tomato coloured tomato colored bulk pack bulk pack kit high-flow heavy duty",
          "vendor": "",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>>Pumps>Water"
          ],
          "attributes": [
            {
              "attr_key": "pack_size",
              "attr_value": "12 pcs",
              "normalized_numeric": 370281309776063000000,
              "normalized_unit": "millimeter"
            },
            {
              "attr_key": "bulkpack",
              "attr_value": "dozen",
              "normalized_numeric": null,
              "normalized_unit": null
            },
            {
              "attr_key": "flow_rate_lpm",
              "attr_value": "120",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "bab80855737457282f045cbe",
            "sku": "13DWW8DX 460",
            "unit_of_measure": "kgs",
            "category": "Industrial>>Pumps>Water",
            "region_availability": [
              "MX"
            ],
            "supplier_rating": 4.5,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "e6d1ad07c7281bfc5b24046af9cfb43bbb0098c0"
        },
        "fields": {
          "_fingerprint.keyword": [
            "e6d1ad07c7281bfc5b24046af9cfb43bbb0098c0"
          ]
        }
      },
      {
        "_index": "lilo_products",
        "_id": "P1BY6V",
        "_score": 2.8634546,
        "_source": {
          "product_id": "P1BY6V",
          "title": "Nitrile Gloves waterproof",
          "description": "kit color blue stainless steel tomato coloured OEM polycarbonate tomato premium corrosion resistant PVC moulding kit economy",
          "vendor": "Andina Equip",
          "price": null,
          "stock": null,
          "currency": null,
          "categories": [
            "Industrial>Pump>Sewage"
          ],
          "attributes": [
            {
              "attr_key": "hp",
              "attr_value": "3",
              "normalized_numeric": null,
              "normalized_unit": null
            }
          ],
          "raw": {
            "_id": "f85b4154dfbbc00c0052a51a",
            "sku": "P1BY6V",
            "unit_of_measure": "Litres",
            "category": "Industrial>Pump>Sewage",
            "region_availability": [
              "AR"
            ],
            "supplier_rating": 3.7,
            "inventory_status": "in_stock",
            "bulk_pack_size": "dozen"
          },
          "orders_count": 0,
          "total_qty": 0,
          "total_revenue": 0,
          "last_order_date": null,
          "_fingerprint": "735d555f5433b6a6930b3f134c52fa10721ebcb4"
        },
        "fields": {
          "_fingerprint.keyword": [
            "735d555f5433b6a6930b3f134c52fa10721ebcb4"
          ]
        }
      }
    ]
  }
}
```

---



import argparse
import json
from elasticsearch import Elasticsearch, helpers
from dotenv import load_dotenv
import os

load_dotenv()
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def bulk_index(es, index, docs):
    def gen():
        for d in docs:
            _id = d.get("product_id")
            yield {
                "_index": index,
                "_id": _id,
                "_source": d
            }

    print(f"Indexing {len(docs)} documents into '{index}'...")
    resp = helpers.bulk(es, gen(), request_timeout=120)
    print("Bulk index complete:", resp)


def main(host, index, file):
    print(f"Connecting to ES host: {host}")
    es = Elasticsearch(hosts=[host], basic_auth=(os.environ("ELASTIC_USER"), os.environ("ELASTIC_PASSWORD")))

    print(f"Loading {file} ...")
    docs = load_json(file)

    # Create index if missing (skip if it exists)
    if not es.indices.exists(index=index):
        print(f"Index '{index}' does not exist. Creating empty index...")
        es.indices.create(index=index)

    bulk_index(es, index, docs)


if __name__ == "__main__":
   
    main('http://localhost:9200', 'lilo_products', 'cleaned_products.json')

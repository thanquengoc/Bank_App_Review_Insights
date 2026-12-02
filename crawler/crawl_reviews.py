"""Crawl Google Play reviews for Vietnamese banking apps.

Output:
  data/raw/reviews_raw.csv       -> full data (not pushed to GitHub, see .gitignore)
  data/sample/sample_reviews.csv -> small anonymized sample (safe to push)
"""

import csv
import random
import time
from google_play_scraper import reviews, Sort

# App Google Play package ID -> bank display name
APPS = {
    "com.mbmobile": "MBBank",
    "com.VCB": "VCB Digibank",
    "vn.com.techcombank.bb.app": "Techcombank Mobile",
    "com.tpb.mb.gprsandroid": "TPBank Mobile",
    "com.vnpay.vpbankonline": "VPBank NEO",
}

REVIEWS_PER_APP = 400
FIELDS = ["reviewId", "bank", "packageId", "rating", "content", "date", "appVersion", "thumbsUp"]

all_rows = []

for package_id, bank_name in APPS.items():
    print(f"Crawling {bank_name} ({package_id}) ...")
    try:
        result, _ = reviews(
            package_id,
            lang="vi",
            country="vn",
            sort=Sort.NEWEST,
            count=REVIEWS_PER_APP,
        )
    except Exception as e:
        print(f"  Failed: {e}")
        continue

    for r in result:
        all_rows.append({
            "reviewId": r.get("reviewId"),
            "bank": bank_name,
            "packageId": package_id,
            "rating": r.get("score"),
            "content": r.get("content"),
            "date": r.get("at"),
            "appVersion": r.get("appVersion") or r.get("reviewCreatedVersion"),
            "thumbsUp": r.get("thumbsUpCount"),
        })

    print(f"  Got {len(result)} reviews.")
    time.sleep(1)  # be polite between apps

with open("data/raw/reviews_raw.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(all_rows)

print(f"\nSaved {len(all_rows)} total reviews to data/raw/reviews_raw.csv")

sample_size = min(20, len(all_rows))
sample_rows = random.sample(all_rows, sample_size) if all_rows else []

with open("data/sample/sample_reviews.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(sample_rows)

print(f"Saved a {sample_size}-row sample to data/sample/sample_reviews.csv")
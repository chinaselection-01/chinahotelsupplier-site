#!/usr/bin/env python3
"""Print the next 2 unpublished topics from daily-queue.json, plus the spec whitelist and redlines."""
import json, csv, os, datetime

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
Q = os.path.join(ROOT, "geo-pipeline", "daily-queue.json")
LOG = os.path.join(ROOT, "geo-pipeline", "publish-log.csv")

q = json.load(open(Q, encoding="utf-8"))
done = set()
if os.path.exists(LOG):
    for r in csv.DictReader(open(LOG, encoding="utf-8")):
        done.add(r["id"])
        done.add(r["slug"])

pending = [t for t in q["topics"] if t["id"] not in done and t["slug"] not in done]
print("TODAY:", datetime.date.today().isoformat())
print("PUBLISHED:", len(done) // 2, "topics | REMAINING IN QUEUE:", len(pending))
print("\n=== SPEC WHITELIST (only these may be used as our specs) ===")
for s in q["spec_whitelist"]:
    print(" -", s)
print("\n=== NEXT 2 TOPICS ===")
for t in pending[:2]:
    print("\n--- %s [%s] ---" % (t["id"], t["type"]))
    for k in ("keyword", "title", "slug", "cluster", "og_image", "spec_basis", "angle", "outline", "related", "redline_note"):
        print("  %s: %s" % (k, t[k]))
if len(pending) < 2:
    print("\n!!! QUEUE RUNNING LOW — append new topics to daily-queue.json !!!")

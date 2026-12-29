#!/usr/bin/env python3
"""One-shot daily publish pipeline.

Usage: python3 geo-pipeline/daily_publish.py geo-pipeline/pages_daily.json

Runs: render+validate English -> i18n extract -> incremental translate ->
9-lang render -> index sync -> nbsp normalize -> re-render -> full verify
(both suites) -> git commit/push -> wait for GitHub Pages -> IndexNow push
-> append publish-log.csv -> write daily report.
"""
import sys, os, json, csv, subprocess, time, datetime, urllib.request, urllib.error

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
PIPE = os.path.join(ROOT, "geo-pipeline")
BASE = "https://chinahotelsupplier.com"
LOG = os.path.join(PIPE, "publish-log.csv")
CACHE = os.path.join(PIPE, "i18n", "translations.json")


def run(cmd, cwd=ROOT, check=True):
    print("\n>>>", " ".join(cmd), flush=True)
    p = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if p.stdout.strip():
        print(p.stdout.strip()[-2500:], flush=True)
    if p.stderr.strip():
        print("STDERR:", p.stderr.strip()[-1500:], flush=True)
    if check and p.returncode != 0:
        raise RuntimeError("FAILED (%d): %s" % (p.returncode, " ".join(cmd)))
    return p


def normalize_nbsp():
    c = json.load(open(CACHE, encoding="utf-8"))
    n = 0
    for s, d in c.items():
        for l, v in d.items():
            if "\xa0" in v or "\u202f" in v:
                c[s][l] = v.replace("\xa0", " ").replace("\u202f", " ")
                n += 1
    json.dump(c, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
    print("normalized nbsp entries:", n)


def indexnow():
    key = open(os.path.join(PIPE, "indexnow_key.txt")).read().strip()
    urls = json.load(open(os.path.join(ROOT, "indexnow_urllist.json"), encoding="utf-8"))
    payload = {"host": "chinahotelsupplier.com", "key": key,
               "keyLocation": "%s/%s.txt" % (BASE, key), "urlList": urls}
    ok = False
    for ep in ["https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"]:
        req = urllib.request.Request(ep, data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "Mozilla/5.0"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print("IndexNow", ep, r.status)
                ok = ok or (r.status == 200)
        except urllib.error.HTTPError as e:
            print("IndexNow", ep, "HTTP", e.code, e.read().decode("utf-8", "replace")[:120])
        except Exception as e:
            print("IndexNow", ep, "ERR", type(e).__name__, str(e)[:120])
    return ok


def main():
    batch = sys.argv[1] if len(sys.argv) > 1 else "geo-pipeline/pages_daily.json"
    data = json.load(open(os.path.join(ROOT, batch), encoding="utf-8"))
    assert len(data) == 2, "Daily batch must contain exactly 2 articles, got %d" % len(data)
    print("=== DAILY PUBLISH:", len(data), "articles ===")

    # 1. Render + 4 validators + register (English)
    run(["python3", "geo-pipeline/render_buyer_page.py", os.path.basename(batch)])

    # 2. i18n pipeline
    run(["python3", "geo-pipeline/i18n_extract.py"])
    run(["python3", "geo-pipeline/i18n_translate.py"])
    normalize_nbsp()
    run(["python3", "geo-pipeline/i18n_render.py"])
    run(["python3", "geo-pipeline/i18n_index.py"])
    normalize_nbsp()
    run(["python3", "geo-pipeline/i18n_render.py"])

    # 3. Full verification (both suites)
    run(["python3", "geo-pipeline/verify_site.py"])
    run(["python3", "geo-pipeline/i18n_verify.py"])

    # 4. Commit & push
    ids = ",".join(d["id"] for d in data)
    run(["git", "add", "-A"])
    p = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT)
    if p.returncode == 0:
        print("Nothing to commit (already published?)")
    else:
        run(["git", "commit", "-q", "-m", "Daily publish %s: %s (v1.1)" % (datetime.date.today().isoformat(), ids)])
        run(["git", "push", "-q", "origin", "main"])

    # 5. Wait for GitHub Pages + verify all new pages live
    for d in data:
        url = "%s/%s" % (BASE, d["slug"])
        live = False
        for i in range(8):
            try:
                req = urllib.request.Request(url, method="HEAD")
                with urllib.request.urlopen(req, timeout=15) as r:
                    if r.status == 200:
                        live = True
                        break
            except Exception:
                pass
            time.sleep(10)
        print("LIVE", "OK" if live else "PENDING", url, flush=True)
        if not live:
            raise RuntimeError("New page not live after wait: %s" % url)

    # 6. IndexNow
    indexnow()

    # 7. Append publish log
    today = datetime.date.today().isoformat()
    with open(LOG, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        for d in data:
            w.writerow([today, d["id"], d["slug"], d["keyword"], d.get("cluster", "longtail"), "published"])
    print("LOGGED", ids)

    # 8. Summary
    total = len([x for x in open(LOG, encoding="utf-8").readlines() if x.strip()]) - 1
    pages = len([x for x in os.listdir(os.path.join(ROOT)) if x.endswith(".html")])
    print("\n=== DONE ===")
    print("Articles published today:", ids)
    print("Total published articles in log:", total)
    print("Sitemap URLs:", len(json.load(open(os.path.join(ROOT, "indexnow_urllist.json"), encoding="utf-8"))))


if __name__ == "__main__":
    main()

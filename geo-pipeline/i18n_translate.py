#!/usr/bin/env python3
"""Batch-translate source strings into 8 languages via Google gtx endpoint.

Features:
  - line-batched requests (fewer calls), with line-count alignment check
  - fallback to per-line translation when a batch misaligns
  - digit-sequence preservation check (specs like Ø225 × H265 mm, 8L, 55L)
  - disk cache for resume (translations.json)
"""
import concurrent.futures
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
I18N = os.path.join(ROOT, "geo-pipeline", "i18n")
SRC = os.path.join(I18N, "source_strings.json")
CACHE = os.path.join(I18N, "translations.json")
LANGS = ["es", "fr", "de", "it", "pt", "nl", "ru", "ar"]


def digits(s):
    return re.findall(r"\d+(?:\.\d+)?", s)


def tr(joined, tl):
    url = ("https://translate.googleapis.com/translate_a/single?client=gtx"
           "&sl=en&tl=" + tl + "&dt=t&q=" + urllib.parse.quote(joined))
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
            return "".join(x[0] for x in data[0] if x[0])
        except Exception:
            if k == 3:
                raise
            time.sleep(0.6 * (k + 1))


def batches(strings, max_chars=1100, max_lines=14):
    out, cur, size = [], [], 0
    for s in strings:
        if cur and (size + len(s) + 1 > max_chars or len(cur) >= max_lines):
            out.append(cur)
            cur, size = [], 0
        cur.append(s)
        size += len(s) + 1
    if cur:
        out.append(cur)
    return out


def translate_lang(strings, tl, cache):
    todo = [s for s in strings if not cache.get(s, {}).get(tl)]
    if not todo:
        print("  %s: already done" % tl, flush=True)
        return
    bs = batches(todo)
    print("  %s: %d strings / %d batches" % (tl, len(todo), len(bs)), flush=True)
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(tr, "\n".join(b), tl): b for b in bs}
        for fut in concurrent.futures.as_completed(futs):
            b = futs[fut]
            try:
                res = fut.result()
                lines = res.split("\n")
            except Exception as e:
                lines = []
            if len(lines) != len(b):
                # fallback: per-line
                for s in b:
                    key = "PER:%s" % s
                    try:
                        r = tr(s, tl).strip()
                    except Exception:
                        r = s
                    cache.setdefault(s, {})[tl] = r
                    done += 1
                continue
            for s, r in zip(b, lines):
                r = r.strip()
                # digit preservation guard
                if digits(s) and digits(r) != digits(s):
                    try:
                        r = tr(s, tl).strip()
                    except Exception:
                        pass
                cache.setdefault(s, {})[tl] = r
                done += 1
            if done % 200 < 15:
                print("    %s %d/%d" % (tl, done, len(todo)), flush=True)
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
    print("  %s: saved (%d)" % (tl, done), flush=True)


if __name__ == "__main__":
    strings = json.load(open(SRC, encoding="utf-8"))
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    for tl in LANGS:
        translate_lang(strings, tl, cache)
    missing = sum(1 for s in strings for tl in LANGS if not cache.get(s, {}).get(tl))
    print("DONE. missing:", missing, "/", len(strings) * len(LANGS))

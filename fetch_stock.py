# -*- coding: utf-8 -*-
"""Fetch curated, permissively-licensed photos from Wikimedia Commons (via curl, to avoid local SSL trust store issues)."""
import json
import re
import subprocess
import pathlib
import urllib.parse
import time

OUT = pathlib.Path(__file__).parent / "stock"
OUT.mkdir(exist_ok=True)
CREDITS = []
UA = "CoplatecPrototypeResearch/1.0 (contact: coplatecsarl@yahoo.fr)"
ALLOWED_LICENSES = ["cc0", "public domain", "cc-by-sa", "cc-by ", "cc by-sa", "cc by", "pdm"]

def curl_json(url):
    r = subprocess.run(["curl", "-s", "--max-time", "25", "-A", UA, url], capture_output=True)
    return json.loads(r.stdout.decode("utf-8"))

def curl_download(url, dest):
    r = subprocess.run(["curl", "-s", "--max-time", "40", "-A", UA, "-o", str(dest), url])
    return r.returncode == 0 and dest.exists() and dest.stat().st_size > 2000

def api_url(params):
    return "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)

def search(query, limit=8):
    data = curl_json(api_url({"action": "query", "list": "search", "srnamespace": 6, "srlimit": limit, "format": "json", "srsearch": query}))
    return [r["title"] for r in data.get("query", {}).get("search", [])]

def imageinfo(title, width=1600):
    data = curl_json(api_url({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata|mime", "iiurlwidth": width, "format": "json"}))
    pages = data.get("query", {}).get("pages", {})
    for _, p in pages.items():
        info = p.get("imageinfo")
        return info[0] if info else None
    return None

def pick_and_download(key, queries, width=1600):
    for query in queries:
        try:
            titles = search(query)
        except Exception as e:
            print(key, "search error", e); continue
        for title in titles:
            if not title.lower().endswith((".jpg", ".jpeg")):
                continue
            try:
                info = imageinfo(title, width)
            except Exception as e:
                print(key, title, "imageinfo error", e); continue
            if not info:
                continue
            meta = info.get("extmetadata", {})
            license_short = meta.get("LicenseShortName", {}).get("value", "").lower()
            if not any(a in license_short for a in ALLOWED_LICENSES):
                continue
            src = info.get("thumburl") or info.get("url")
            if not src:
                continue
            dest = OUT / (key + ".jpg")
            if curl_download(src, dest):
                artist = re.sub("<[^<]+?>", "", meta.get("Artist", {}).get("value", "Wikimedia Commons"))
                CREDITS.append({"key": key, "title": title, "license": meta.get("LicenseShortName", {}).get("value", ""), "artist": artist, "source": info.get("descriptionurl", src)})
                print("OK", key, "<-", title, "|", license_short)
                return True
    print("FAILED", key)
    return False

TARGETS = [
    ("sector-banque", ["bank branch interior modern", "bank counter interior"]),
    ("sector-microfinance", ["small office Africa business", "cooperative office interior"]),
    ("sector-administration", ["government office building modern", "city hall interior modern"]),
    ("sector-industrie", ["factory production line industrial", "industrial plant interior workers"]),
    ("sector-hopital", ["hospital corridor modern", "hospital interior clean"]),
    ("sector-universite", ["university campus building", "university lecture hall"]),
    ("sector-telecom", ["telecommunications tower", "fiber optic technician splicing"]),
    ("sector-commerce", ["retail store interior modern", "supermarket interior aisle"]),
    ("sector-energie", ["power plant control room", "electrical substation"]),
    ("solution-videosurveillance", ["CCTV security camera building", "surveillance camera outdoor wall"]),
    ("solution-informatique", ["server room data center", "data center racks"]),
    ("solution-reseaux", ["network patch panel cabling", "structured cabling server rack"]),
    ("hero-controlroom", ["control room monitors operators", "network operations center"]),
]

if __name__ == "__main__":
    for key, queries in TARGETS:
        pick_and_download(key, queries)
        time.sleep(0.2)
    (OUT / "CREDITS.json").write_text(json.dumps(CREDITS, indent=2, ensure_ascii=False), encoding="utf-8")
    print("done", len(CREDITS))

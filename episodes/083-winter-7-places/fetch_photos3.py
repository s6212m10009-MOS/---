"""ค้นรูปจริงจาก Wikimedia Commons (ไลเซนส์เสรี) -> photos/cand/{place}_{k}.jpg + photos/cand/meta.json"""
import json, sys, time, os, urllib.parse, urllib.request, urllib.error, re
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "thai-shorts-photo-picker/1.0 (educational)"}
Q = {"redlotus3": ["ทะเลบัวแดง", "บัวแดง หนองหาน", "Red Lotus Sea", "Talay Bua Daeng Udon", "red water lily lake Thailand", "Nymphaea rubra Thailand lake", "Kumphawapi"]}
meta = {}
for key, qs in Q.items():
    got = []
    for q in qs:
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrnamespace=6,
             gsrsearch=q + " filetype:bitmap", gsrlimit=12, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1280))
        for tr in range(6):
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA))); time.sleep(1); break
            except urllib.error.HTTPError:
                time.sleep(10 * (tr + 1))
        for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
            ii = p["imageinfo"][0]; em = ii.get("extmetadata", {})
            lic = em.get("LicenseShortName", {}).get("value", "")
            if ii["width"] < 1000 or ii["width"] < ii["height"] * 0.9 or not re.search(r"CC|Public domain|PD", lic, re.I) or "NC" in lic:
                continue
            if any(g["title"] == p["title"] for g in got):
                continue
            art = re.sub("<[^>]+>", "", em.get("Artist", {}).get("value", "")).strip()
            got.append(dict(title=p["title"], thumb=ii["thumburl"], page=ii["descriptionurl"], license=lic, artist=art))
    got = got[:9]
    for k, g in enumerate(got):
        fn = f"photos/cand/{key}_{k}.jpg"
        for tr in range(5):
            if os.path.exists(fn): break
            try:
                open(fn, "wb").write(urllib.request.urlopen(urllib.request.Request(g["thumb"], headers=UA)).read()); time.sleep(1.5)
            except urllib.error.HTTPError as e:
                print("retry", e.code, flush=True); time.sleep(8 * (tr + 1))
        g["file"] = fn
    meta[key] = got
    print(key, len(got), [g["title"][5:50] for g in got])
json.dump(meta, open("photos/cand/meta3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

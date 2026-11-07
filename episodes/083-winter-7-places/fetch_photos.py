"""ค้นรูปจริงจาก Wikimedia Commons (ไลเซนส์เสรี) -> photos/cand/{place}_{k}.jpg + photos/cand/meta.json"""
import json, sys, urllib.parse, urllib.request, re
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "thai-shorts-photo-picker/1.0 (educational)"}
Q = {"pangung": ["Pang Ung", "Pang Tong reservoir Mae Hong Son"], "inthanon": ["Doi Inthanon frost", "Doi Inthanon"],
     "phuchifa": ["Phu Chi Fa"], "samerdao": ["Doi Samer Dao", "Si Nan National Park"],
     "phutubberk": ["Phu Thap Boek", "Phu Tub Berk"], "phukradueng": ["Phu Kradueng"], "redlotus": ["Red Lotus Sea Udon Thani", "Nong Han Kumphawapi lotus"]}
meta = {}
for key, qs in Q.items():
    got = []
    for q in qs:
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrnamespace=6,
             gsrsearch=q + " filetype:bitmap", gsrlimit=12, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1280))
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA)))
        for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
            ii = p["imageinfo"][0]; em = ii.get("extmetadata", {})
            lic = em.get("LicenseShortName", {}).get("value", "")
            if ii["width"] < 1000 or ii["width"] < ii["height"] * 0.9 or not re.search(r"CC|Public domain|PD", lic, re.I) or "NC" in lic:
                continue
            if any(g["title"] == p["title"] for g in got):
                continue
            art = re.sub("<[^>]+>", "", em.get("Artist", {}).get("value", "")).strip()
            got.append(dict(title=p["title"], thumb=ii["thumburl"], page=ii["descriptionurl"], license=lic, artist=art))
    got = got[:6]
    for k, g in enumerate(got):
        fn = f"photos/cand/{key}_{k}.jpg"
        open(fn, "wb").write(urllib.request.urlopen(urllib.request.Request(g["thumb"], headers=UA)).read())
        g["file"] = fn
    meta[key] = got
    print(key, len(got), [g["title"][5:50] for g in got])
json.dump(meta, open("photos/cand/meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

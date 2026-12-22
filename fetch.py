import requests, re, html as H
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
r = s.get("https://cuigames.itch.io/", timeout=60)
links = sorted(set(re.findall(r'href="(https://cuigames\.itch\.io/[^"#?]+)"', r.text)))
print("PROFILE", r.status_code, len(links))
for l in links:
    print("LINK", l)
cands = [l for l in links if any(k in l.lower() for k in ["m29", "magnum", "revolver", "p50", "m5k", "victory", "l49", "fps-arms"])]
for u in cands[:10]:
    try:
        rr = s.get(u, timeout=60); t = rr.text
        title = re.search(r'<title>(.*?)</title>', t, re.S)
        price = re.findall(r'\$\d+(?:\.\d+)?', t)[:4]
        m = re.search(r'<meta name="description" content="([^"]*)"', t)
        low = t.lower()
        print("PAGE", u, rr.status_code, title.group(1).strip()[:80] if title else "", "price", price, "armsWords", low.count("arms"), low.count("hands"), low.count("rigged"))
        if m: print("  DESC", H.unescape(m.group(1))[:350])
        # 查是否免费下载（Download Now / $0）
        print("  freeWords", ('download now' in low), ('name="csrf_token"' in t), re.findall(r'data-upload_id="(\d+)"', t)[:5])
    except Exception as e:
        print("ERR", u, e)
print("PROBE_DONE")

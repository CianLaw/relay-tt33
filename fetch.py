import requests, re, html as H
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def cells(url):
    r = s.get(url, timeout=60); t = r.text
    out = []
    for m in re.finditer(r'<div[^>]*class="[^"]*game_cell[^"]*"[\s\S]*?(?=<div[^>]*class="[^"]*game_cell|$)', t):
        b = m.group(0)
        a = re.search(r'href="(https://[a-z0-9-]+\.itch\.io/[^"#?]+)"', b)
        ti = re.search(r'class="title[^"]*"[^>]*>([^<]+)', b)
        if a and ti:
            out.append((a.group(1), H.unescape(ti.group(1)).strip(), ('free' if '$' not in b[:1500] else 'paid?')))
    return r.status_code, out
for url in ["https://itch.io/game-assets/free/tag-first-person", "https://itch.io/search?q=fps+arms", "https://itch.io/search?q=free+animated+fps+arms", "https://itch.io/search?q=free+weapon+with+arms+godot"]:
    try:
        st, cs = cells(url)
        seen = set(); res = []
        for u, ti, pr in cs:
            if u in seen: continue
            seen.add(u); res.append((u, ti))
        print("SEARCH", url, st, len(res))
        for u, ti in res[:24]:
            print("  ", ti[:46], "|", u.replace("https://", ""))
    except Exception as e:
        print("ERR", url, e)
print("DONE2")

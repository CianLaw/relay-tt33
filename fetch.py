import requests, re, html as H
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def cells(url):
    r = s.get(url, timeout=60); t = r.text
    out = []; seen = set()
    for m in re.finditer(r'<div[^>]*class="[^"]*game_cell[^"]*"[\s\S]*?(?=<div[^>]*class="[^"]*game_cell|$)', t):
        b = m.group(0)
        a = re.search(r'href="(https://[a-z0-9-]+\.itch\.io/[^"#?]+)"', b)
        ti = re.search(r'class="title[^"]*"[^>]*>([^<]+)', b)
        if a and ti and a.group(1) not in seen:
            seen.add(a.group(1)); out.append((a.group(1), H.unescape(ti.group(1)).strip(), ('$' in b[:2500])))
    return out
qs = ["fps+arms", "fps+viewmodel", "first+person+arms", "animated+pistol+arms", "fps+hands+weapon", "free+fps+arms+animated+glb"]
for q in qs:
    try:
        cs = cells("https://itch.io/search?q=" + q)
        print("Q", q, len(cs))
        for u, ti, paid in cs[:11]:
            print("  ", ("P" if paid else "F"), ti[:40], "|", u.replace("https://", ""))
    except Exception as e:
        print("ERR", q, e)
print("DONE3")

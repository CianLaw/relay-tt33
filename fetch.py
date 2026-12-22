import requests, re, html as H
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
urls = [
 "https://bitkiln.itch.io/psx-horror-fps-kit-free-sampler",
 "https://gmingassets.itch.io/psx-horror-fps-arms-weapons-free-sample",
 "https://eh98.itch.io/low-poly-weapons-free-sample",
 "https://coppercube-651.itch.io/fps-hands-weopon-animation-project",
 "https://wladekesz.itch.io/free-fps-starter-pack-for-shooters-godot-48-beta-5",
 "https://fanix3d.itch.io/psx-fps-arms-free-hands-flashlight",
]
for u in urls:
    try:
        r = s.get(u, timeout=60); t = r.text; low = t.lower()
        m = re.search(r'<meta name="description" content="([^"]*)"', t)
        price = re.findall(r'\$\d+(?:\.\d+)?', t)[:3]
        print("URL", u.split(".itch.io/")[0].split("//")[1], u.split(".itch.io/")[1], "st", r.status_code, "$", price)
        print("  DESC", H.unescape(m.group(1))[:330] if m else "")
        for k in ["commercial", "rigged", "glb", "fbx", "godot", "download now", "reload", "pistol", "rifle", "shotgun", "lead pipe"]:
            print("   ", k, low.count(k), end="")
        print()
    except Exception as e:
        print("ERR", u, e)
print("DONE4")

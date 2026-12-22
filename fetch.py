import requests, re, sys
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def log(*a): print(*a, flush=True)
base = "https://liminalprops.itch.io/free-animated-tt-33-pistol-hd-pbr-fps-weapon-with-arms"
r = s.get(base, timeout=60); html0 = r.text
m = re.search(r'name="csrf_token" value="([^"]+)"', html0)
csrf = m.group(1)
r = s.post(base + "/download_url", data={"csrf_token": csrf}, headers={"Referer": base, "X-Requested-With": "XMLHttpRequest"}, timeout=60)
dl = r.json()["url"]
r = s.get(dl, timeout=60); html = r.text
srcs = re.findall(r'<script[^>]+src="([^"]+)"', html)
log("SRCS", srcs)
for src in srcs:
    if src.startswith('//'): src = 'https:' + src
    if not src.startswith('http'): continue
    try:
        js = s.get(src, timeout=60).text
    except Exception as e:
        log('js err', src, e); continue
    for kw in ['game_download', '/file/']:
        for mt in list(re.finditer(re.escape(kw), js))[:4]:
            log('JS['+src.split('/')[-1][:24]+']', js[max(0,mt.start()-260):mt.start()+260].replace('\n',' '))
            log('---')
sys.exit(0)

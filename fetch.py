import requests, re, sys, json, time, os
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def log(*a): print(*a, flush=True)
base = "https://liminalprops.itch.io/free-animated-tt-33-pistol-hd-pbr-fps-weapon-with-arms"
r = s.get(base, timeout=60); html0 = r.text
log("page", r.status_code, len(html0))
m = re.search(r'name="csrf_token" value="([^"]+)"', html0) or re.search(r'csrf_token["\']?\s*[:=]\s*["\']([^"\']+)', html0)
csrf = m.group(1)
r = s.post(base + "/download_url", data={"csrf_token": csrf}, headers={"Referer": base, "X-Requested-With": "XMLHttpRequest"}, timeout=60)
dl = r.json()["url"]
log("dl url", dl)
r = s.get(dl, timeout=60); html = r.text; log("dl page", r.status_code, len(html))
ids = re.findall(r'data-upload_id="(\d+)"', html)
names = re.findall(r'title="([^"]+\.zip)"', html)
log("ids", ids, "names", names)
cands = []
for i, uid in enumerate(ids):
    cands.append((uid, names[i] if i < len(names) else ""))
from urllib.parse import unquote
seg = dl.rstrip('/').split('/')[-1]
keys = [unquote(seg), seg]
for key in keys:
    for uid, nm in cands:
        if nm and "Shooting" in nm: continue
        rf = s.post(f"{base}/file/{uid}?source=game_download&key={key}", data={"csrf_token": csrf}, headers={"Referer": dl}, timeout=60)
        log("file try", uid, nm, rf.status_code, rf.text[:160])
        try:
            furl = rf.json()["url"]
        except Exception:
            continue
        log("downloading", furl[:120])
        with s.get(furl, stream=True, timeout=300) as rr:
            rr.raise_for_status()
            n = 0
            with open("pack.zip", "wb") as f:
                for ch in rr.iter_content(1 << 20):
                    f.write(ch); n += len(ch)
        log("downloaded bytes", n)
        if n > 1000 and open("pack.zip", "rb").read(2) == b"PK":
            log("DONE", os.path.getsize("pack.zip")); sys.exit(0)
log("FAILED")

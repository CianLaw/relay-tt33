import requests, re, sys, json, time, os
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def log(*a): print(*a, flush=True)
base = "https://liminalprops.itch.io/free-animated-tt-33-pistol-hd-pbr-fps-weapon-with-arms"
r = s.get(base, timeout=60); html0 = r.text
log("page", r.status_code, len(html0))
m = re.search(r'name="csrf_token" value="([^"]+)"', html0) or re.search(r'csrf_token["\']?\s*[:=]\s*["\']([^"\']+)', html0)
log("csrf", bool(m))
if not m:
    log(html0[:1500]); sys.exit(0)
csrf = m.group(1)
r = s.post(base + "/download_url", data={"csrf_token": csrf}, headers={"Referer": base, "X-Requested-With": "XMLHttpRequest"}, timeout=60)
log("download_url", r.status_code, r.text[:300])
dl = r.json()["url"]
log("dl url", dl)
r = s.get(dl, timeout=60); html = r.text; log("dl page", r.status_code, len(html))
ids = re.findall(r'data-upload_id="(\d+)"', html)
log("upload ids", ids)
key = dl.rstrip('/').split('/')[-1]
names = re.findall(r'title="([^"]+\.zip)"', html)
log("names", names)
cands2 = []
for i, uid in enumerate(ids):
    nm = names[i] if i < len(names) else ""
    cands2.append((uid, nm))
log("cands", cands2)
if not ids:
    log(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html))[:1200])
    log(re.findall(r'/file/(\d+)', html)[:10])
order = sorted(cands2, key=lambda t: (0 if ("TT33" in t[1] or "Free" in t[1]) else 1))
for uid, nm in order:
    rf = s.post(f"{base}/file/{uid}?source=game_download&key={key}", data={"csrf_token": csrf}, headers={"Referer": dl}, timeout=60)
    log("file", uid, nm, rf.status_code, rf.text[:200])
    try:
        j = rf.json(); furl = j["url"]
    except Exception as e:
        log("json err", e); continue
    if nm and "Shooting" in nm:
        log("skip shooting"); continue
    log("downloading", furl[:120])
    with s.get(furl, stream=True, timeout=300) as rr:
        rr.raise_for_status()
        n = 0
        with open("pack.zip", "wb") as f:
            for ch in rr.iter_content(1 << 20):
                f.write(ch); n += len(ch)
    log("downloaded bytes", n)
    if n > 1000 and open("pack.zip", "rb").read(2) == b"PK":
        break
log("DONE", os.path.getsize("pack.zip") if os.path.exists("pack.zip") else -1)

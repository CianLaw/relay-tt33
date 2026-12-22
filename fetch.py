import requests, re, sys, os
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
s = requests.Session(); s.headers.update({"User-Agent": UA})
def log(*a): print(*a, flush=True)
base = "https://liminalprops.itch.io/free-animated-tt-33-pistol-hd-pbr-fps-weapon-with-arms"
r = s.get(base, timeout=60); html0 = r.text
csrf = re.search(r'name="csrf_token" value="([^"]+)"', html0).group(1)
xhr = {"X-Requested-With": "XMLHttpRequest", "Referer": base}
r = s.post(base + "/download_url", data={"csrf_token": csrf}, headers=xhr, timeout=60)
dl = r.json()["url"]
r = s.get(dl, timeout=60); html = r.text; log("dl page", r.status_code, len(html))
ids = re.findall(r'data-upload_id="(\d+)"', html)
names = re.findall(r'title="([^"]+\.(?:zip|rar|7z))"', html)
log("ids", ids, "names", names)
for i, uid in enumerate(ids):
    nm = names[i] if i < len(names) else ""
    if nm and ('Shoo' in nm or 'Range' in nm or 'Demo' in nm):
        continue
    params = {"source": "game_download", "after_download_lightbox": "1", "as_props": "1"}
    rf = s.post(f"{base}/file/{uid}", params=params, data={"csrf_token": csrf}, headers={**xhr, "Referer": dl}, timeout=60)
    log("file", uid, nm, rf.status_code, rf.text[:200])
    try:
        furl = rf.json()["url"]
    except Exception:
        continue
    log("downloading", furl[:100])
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

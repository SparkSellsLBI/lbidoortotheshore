"""Downloads the images and video still served from the old Luxury Presence site into assets/img,
so the site keeps working after Luxury Presence is cancelled. Run on your Mac from the repo root:
    python3 _build/fetch_assets.py && python3 -I _build/build.py
"""
import os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import REMOTE
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name, url in REMOTE.items():
    out = os.path.join(ROOT, "assets", "img", name)
    if os.path.exists(out):
        print("have", name); continue
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "image/jpeg,image/png,video/mp4,*/*"})
    with urllib.request.urlopen(req, timeout=60) as r, open(out, "wb") as f:
        f.write(r.read())
    print("saved", name)

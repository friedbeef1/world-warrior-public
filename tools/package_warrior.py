import re, base64, hashlib, pathlib, shutil, zipfile, sys
from PIL import Image
ver = sys.argv[1] if len(sys.argv) > 1 else "v28"
src = pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path("world-warrior-championship.html")
out = pathlib.Path(f"warrior-site-{ver}")
if out.exists(): shutil.rmtree(out)
(out/"assets").mkdir(parents=True)
html = src.read_text(errors="ignore")
print("source MB", len(html)/1e6)
extmap={"image/webp":"webp","image/png":"png","image/jpeg":"jpg","audio/mpeg":"mp3","audio/mp3":"mp3","audio/wav":"wav","audio/ogg":"ogg","font/woff2":"woff2","application/font-woff2":"woff2","application/octet-stream":"bin"}
seen={}
def repl(m):
    mime=m.group(1); data=m.group(2)
    h=hashlib.sha256(data.encode()).hexdigest()[:12]
    if h in seen: return seen[h]
    ext=extmap.get(mime, mime.split("/")[-1].split("+")[0])
    name=f"assets/{h}.{ext}"
    (out/name).write_bytes(base64.b64decode(data))
    seen[h]=name
    return name
html=re.sub(r"data:([\w/+.-]+);base64,([A-Za-z0-9+/=]+)", repl, html)
# fix octet-stream audio and shrink pngs to webp
for p in list((out/"assets").iterdir()):
    if p.suffix==".bin":
        head=p.read_bytes()[:4]
        ext=".mp3" if head[:3]==b"ID3" or head[:2] in (b"\xff\xfb",b"\xff\xf3",b"\xff\xf2") else ".wav" if head==b"RIFF" else ".bin"
        if ext!=".bin":
            q=p.with_suffix(ext); p.rename(q); html=html.replace(p.name,q.name)
    elif p.suffix==".png":
        q=p.with_suffix(".webp")
        Image.open(p).save(q,"WEBP",quality=82,method=6)
        html=html.replace(p.name,q.name); p.unlink()
(out/"index.html").write_text(html)
refs=sorted(set(re.findall(r"assets/[\w.-]+",html)))
missing=[r for r in refs if not (out/r).exists()]
print("assets",len(seen),"refs",len(refs),"missing",missing)
print("site MB",sum(p.stat().st_size for p in out.rglob("*") if p.is_file())/1e6)
zpath=pathlib.Path(f"warrior-site-{ver}.zip")
with zipfile.ZipFile(zpath,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(out.rglob("*")):
        if p.is_file(): z.write(p,p.relative_to(out))
print("zip MB",zpath.stat().st_size/1e6, zpath)

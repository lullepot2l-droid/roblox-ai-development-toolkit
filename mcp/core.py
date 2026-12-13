import os
from pathlib import Path
from collections import Counter

ROOT = Path(os.environ["ROBLOX_PROJECT_ROOT"]).resolve(strict=True)
if not ROOT.is_dir():
    raise ValueError("ROBLOX_PROJECT_ROOT must be a directory")
SKIP = {".git", "node_modules", ".venv", "__pycache__", ".env"}
def files():
    count = 0
    for folder, dirs, names in os.walk(ROOT, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".") and not (Path(folder)/d).is_symlink())
        for name in sorted(names):
            p = Path(folder)/name
            if p.is_symlink() or name.startswith(".") or not p.is_file():
                continue
            if not p.resolve().is_relative_to(ROOT):
                continue
            count += 1
            if count > 10000:
                return
            yield p

def scan():
    counts = Counter(p.suffix.lower() or "(none)" for p in files())
    return {"extensions": dict(counts), "files": sum(counts.values()), "limit": 10000}

def assets():
    kinds = {".fbx":"model", ".obj":"model", ".gltf":"model", ".glb":"model", ".png":"image", ".jpg":"image", ".jpeg":"image", ".webp":"image", ".ogg":"audio", ".wav":"audio", ".mp3":"audio", ".rbxm":"roblox", ".rbxmx":"roblox"}
    result = []
    for p in files():
        if p.suffix.lower() in kinds:
            result.append({"path":str(p.relative_to(ROOT)), "kind":kinds[p.suffix.lower()], "bytes":p.stat().st_size})
            if len(result) >= 500:
                break
    return {"assets":result,"limit":500}

def analyze():
    result = []
    checked = 0
    for p in files():
        if p.suffix.lower() not in {".lua",".luau"} or p.stat().st_size > 512000:
            continue
        checked += 1
        for n,line in enumerate(p.read_text(encoding="utf-8",errors="replace").splitlines(),1):
            for pattern, note in [("while true do","Review loop yielding"),("loadstring(","Review dynamic code execution"),("wait(","Review legacy wait usage"),("OnServerEvent","Review server-side input validation")]:
                if pattern in line:
                    result.append({"path":str(p.relative_to(ROOT)),"line":n,"review":note})
                    if len(result)>=300:
                        return {"findings":result,"checked":checked,"truncated":True,"heuristic":True}
    return {"findings":result,"checked":checked,"truncated":False,"heuristic":True}

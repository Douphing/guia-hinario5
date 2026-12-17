#!/usr/bin/env python3
"""Build a compact Pages artifact; never delete or edit tracked source files."""
import concurrent.futures
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / "_site"
LIMIT = 850_000_000
R2 = "https://pub-7199add30ab64a9dbb3534ca0f86ae57.r2.dev/audio/"
PRIMARY = ("index.html", "teste-multimidia.html", "indexUV.html")
tracked = [Path(p) for p in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0") if p]
published = [p for p in tracked if p.parts[0] not in (".github", "scripts") and p.name != "AGENTS.md" and not any(part.startswith(".") for part in p.parts)]
audio_pattern = re.compile(r"audio/hino-(\d+)\.mp3")
remote_pattern = re.compile(re.escape(R2) + r"hino-(\d+)\.mp3")
local_pattern = re.compile(r"(?<![\w/])(?:\./)?audio/hino-(\d+)\.mp3")
dynamic_pattern = re.compile(r"""['"\x60](?:\./)?audio/hino-['"\x60]""")
protected = {74, 76}
remote_sets = []
for name in PRIMARY:
    p = Path(name)
    if not p.is_file():
        sys.exit(f"Arquivo obrigatório ausente: {p}")
    remote_sets.append({int(n) for n in remote_pattern.findall(p.read_text(encoding="utf-8"))})

# Preserve literal local references, and all keys in the calibrated audio maps.
for p in published:
    if p.suffix.lower() not in (".html", ".js", ".json") or p.parts[0] == "docs":
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    protected.update(int(n) for n in local_pattern.findall(t))
    if dynamic_pattern.search(t):
        maps = list(re.finditer(r"\bconst\s+MAPS\s*=\s*(?=\{)", t))
        if not maps:
            sys.exit(f"Referência local dinâmica não reconhecida: {p}. Revisar antes de excluir MP3.")
        for m in maps:
            obj, _ = json.JSONDecoder().raw_decode(t[m.end():])
            protected.update(int(n) for n in obj if n.isdecimal())

common = set.intersection(*remote_sets)
candidates = {}
for p in published:
    m = audio_pattern.fullmatch(p.as_posix())
    if m and int(m[1]) in common and int(m[1]) not in protected:
        candidates[p] = R2 + p.name

def check(item):
    path, url = item
    try:
        request = urllib.request.Request(url, headers={"Range": "bytes=0-4095", "User-Agent": "Guia-Hinario-Pages-Audit/1.0"})
        with urllib.request.urlopen(request, timeout=18) as response:
            data = response.read(4096)
            mime = response.headers.get_content_type()
            signature = data.startswith(b"ID3") or any(data[i] == 255 and (data[i+1] & 224) == 224 for i in range(max(0, len(data)-1)))
            if response.status not in (200,206) or not data or not signature or mime not in ("audio/mpeg","audio/mp3","application/octet-stream","binary/octet-stream"):
                raise ValueError(f"resposta inválida: {response.status}, {mime}")
        return path, None
    except Exception as e:
        return path, str(e)

print(f"MP3 candidatos: {len(candidates)}. Hinos protegidos: {sorted(protected)}", flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    outcomes = list(pool.map(check, candidates.items()))
failures = [(p,e) for p,e in outcomes if e]
if failures:
    for p,e in failures:
        print(f"R2 não confirmado: {p}: {e}", flush=True)
    sys.exit("Publicação interrompida: não remover arquivos sem confirmar o R2.")
omitted = set(candidates)
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for p in published:
    if p in omitted:
        continue
    if p.is_symlink() or not p.is_file():
        sys.exit(f"Arquivo inesperado: {p}")
    target = OUT / p
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, target)
    if p.suffix.lower() in (".html",".js") and hashlib.sha256(p.read_bytes()).digest() != hashlib.sha256(target.read_bytes()).digest():
        sys.exit(f"Falha de integridade: {p}")
(OUT / ".nojekyll").touch()
for required in (*PRIMARY, "sw.js", "manifest.webmanifest", "robots.txt", "sitemap.xml", "audio/hino-74.mp3", "audio/hino-76.mp3"):
    if not (OUT / required).is_file():
        sys.exit(f"Recurso obrigatório não publicado: {required}")
total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
print(f"MP3 omitidos do pacote (originais mantidos no Git): {len(omitted)}")
print(f"Pacote estático: {total:,} bytes ({total/1e6:.2f} MB)")
if total > LIMIT:
    sys.exit(f"Pacote excede a margem segura de {LIMIT:,} bytes. Não publicar.")
print("Integridade estática e disponibilidade inicial dos substitutos R2 verificadas. Validação musical e de navegador continua necessária.")

#!/usr/bin/env python3
"""Vendor the pinned upstream repos listed in sources.lock.json into ../assets/vendor/.

A file is read from a local checkout (../<repo>, /workspace/<repo>, or $SOURCES_ROOT/<repo>) only when that
checkout's HEAD is the pinned commit (read with git show, so local edits are ignored). Otherwise it is
fetched from raw.githubusercontent.com at the pinned sha. SHA-256 of every file is written to manifest.json.
"""
import hashlib, json, os, shutil, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "vendor")
LOCK = json.load(open(os.path.join(HERE, "sources.lock.json")))

# Branch code -> (nametag file prefix, builder branch code)
BRANCHES = {"USA": ("usa", "ARMY"), "USN": ("usn", "NAVY"), "USMC": ("usmc", "USMC"),
            "USAF": ("usaf", "USAF"), "USSF": ("ussf", "USSF"), "USCG": ("uscg", "USCG")}
GRADES = ["E-%d" % n for n in range(1, 10)] + ["W-%d" % n for n in range(1, 6)] + ["O-%d" % n for n in range(1, 12)]

# Block 13 campaign award (ribbon catalog id) -> streamer preset id
STREAMERS = [("ksm", "korea", "Korean Service"), ("vsm", "vietnam", "Vietnam Service"),
             ("afem", "afem", "Armed Forces Expeditionary"), ("swasm", "gulf", "Southwest Asia Service"),
             ("kcm", "kosovo", "Kosovo Campaign"), ("gwotem", "gwote", "Global War on Terrorism Expeditionary"),
             ("acm", "afghanistan", "Afghanistan Campaign"), ("icm", "iraq", "Iraq Campaign"),
             ("ircm", "inherent-resolve", "Inherent Resolve")]

def local_repo(repo, sha):
    roots = [os.environ.get("SOURCES_ROOT", ""), os.path.dirname(ROOT), "/workspace"]
    for base in filter(None, roots):
        d = os.path.join(base, repo)
        if os.path.isdir(os.path.join(d, ".git")):
            r = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True)
            if r.stdout.strip() == sha:
                return d
    return None

def read(repo, path, local):
    sha = LOCK["sources"][repo]["sha"]
    if local:
        r = subprocess.run(["git", "-C", local, "show", sha + ":" + path], capture_output=True)
        if r.returncode == 0:
            return r.stdout
    url = "https://raw.githubusercontent.com/%s/%s/%s/%s" % (LOCK["owner"], repo, sha, path)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as res:
                return res.read()
        except Exception as e:
            if attempt == 2:
                sys.exit("Fetch failed: %s (%s)" % (url, e))

def write(rel, data):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(data)
    return hashlib.sha256(data).hexdigest()

def streamer_core(html):
    src = html.decode("utf-8")
    a, b = src.index("  const L = {"), src.index("  const clone = (o)")
    tpl = open(os.path.join(HERE, "streamer-core.template.js"), encoding="utf-8").read()
    meta = LOCK["sources"]["streamer"]
    return tpl.replace("/*__DATA__*/", src[a:b].rstrip()).replace("__SHA__", meta["sha"]).replace("__VERSION__", meta["version"]).encode("utf-8")

def main():
    src, hashes = LOCK["sources"], {}
    locals_ = {repo: local_repo(repo, m["sha"]) for repo, m in src.items()}
    for repo in src:
        print(repo, src[repo]["sha"][:7], "local " + locals_[repo] if locals_[repo] else "raw.githubusercontent.com")
    # nametag ranks
    jobs = []
    for code, (prefix, _) in BRANCHES.items():
        for g in GRADES:
            jobs.append((code, g, "%s_%s.svg" % (prefix, g.lower())))
    listing = json.load(open(os.path.join(HERE, "nametag-ranks.json")))
    jobs = [j for j in jobs if j[2] in listing]
    if len(jobs) != len(listing):
        sys.exit("nametag-ranks.json has files that do not match <branch>_<grade>.svg")
    global OUT
    final, OUT = OUT, OUT + ".tmp"  # build beside, swap in only when every fetch worked
    shutil.rmtree(OUT, ignore_errors=True)
    with ThreadPoolExecutor(8) as ex:
        blobs = list(ex.map(lambda j: read("nametag", "ranks/" + j[2], locals_["nametag"]), jobs))
    ranks = {}
    for (code, g, name), data in zip(jobs, blobs):
        rel = "nametag/ranks/" + name
        hashes[rel] = write(rel, data)
        ranks.setdefault(code, {})[g] = "assets/vendor/" + rel
    rel = "awards/ribbon-catalog.json"
    hashes[rel] = write(rel, read("awards", src["awards"]["files"][0], locals_["awards"]))
    rel = "streamer/streamer-core.js"
    hashes[rel] = write(rel, streamer_core(read("streamer", "index.html", locals_["streamer"])))
    for path in src["shadowbox"]["files"]:
        rel = "shadowbox/" + path
        hashes[rel] = write(rel, read("shadowbox", path, locals_["shadowbox"]))
    manifest = {
        "sources": {r: {"sha": m["sha"], "version": m["version"]} for r, m in src.items()},
        "branchCodes": {b: code for code, (_, b) in BRANCHES.items()},
        "ranks": ranks,
        "streamers": [{"award": a, "preset": p, "keyword": k} for a, p, k in STREAMERS],
        "awards": {"catalog": "assets/vendor/awards/ribbon-catalog.json", "source": src["awards"]},
        "files": hashes,
    }
    write("manifest.json", (json.dumps(manifest, indent=1) + "\n").encode("utf-8"))
    shutil.rmtree(final, ignore_errors=True)
    os.rename(OUT, final)
    print("vendored", len(jobs), "ranks,", len(hashes), "files ->", os.path.relpath(final, ROOT))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bundle the Gravit Verifier (a pinned tag) for the in-browser sandbox.

Reads files from the verifier repository at the tag (git show), writes
sandbox/bundle.json: Python sources, bindings, TEST registry and trust root,
golden vectors and a few example artifacts, plus the tag, commit and a
SHA-256 of every file so the bundle can be compared with the repository.
"""
import hashlib, json, subprocess, sys
from pathlib import Path

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "gravit-verifier-public")
TAG = sys.argv[2] if len(sys.argv) > 2 else "v0.6.0"
OUT = Path(__file__).resolve().parent.parent / "sandbox" / "bundle.json"
FILES = ["gravit_verifier/__init__.py", "gravit_verifier/kernel.py", "gravit_verifier/registry.py",
         "gravit_verifier/loader.py", "gravit_verifier/explain.py",
         "gravit_verifier/artifact.py", "gravit_verifier/mandate.py", "gravit_verifier/timestamps.py",
         "tests/golden/bindings.json", "tests/golden/registry.json", "tests/golden/registry.json.sig",
         "tests/golden/trust_root.json", "tests/golden/vectors.json"]

def show(path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{TAG}:{path}"], check=True,
                          capture_output=True).stdout

commit = subprocess.run(["git", "-C", str(REPO), "rev-list", "-n1", TAG], check=True,
                        capture_output=True, text=True).stdout.strip()
files = {p: show(p).decode("utf-8") for p in FILES}
bundle = {"verifier_tag": TAG, "verifier_commit": commit,
          "source": "https://github.com/gon-foundation/verifier",
          "sha256": {p: hashlib.sha256(c.encode("utf-8")).hexdigest() for p, c in files.items()},
          "files": files}
OUT.write_text(json.dumps(bundle, ensure_ascii=False, sort_keys=True), encoding="utf-8")
print(f"{OUT} {OUT.stat().st_size // 1024} KB, {TAG} {commit[:7]}")

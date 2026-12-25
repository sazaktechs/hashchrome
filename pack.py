"""Packs the zip for the Chrome Web Store: python pack.py OUT.zip"""
import subprocess, sys, zipfile
files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
files = [f for f in files if not f.startswith(("test/", "store/", "images/", ".")) and f not in ("README.md", "pack.py")]
with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f)
print(len(files), "files")

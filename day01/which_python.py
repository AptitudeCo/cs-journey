"""which_python.py — prove WHICH interpreter is running, in one line of output.

Run it three ways; all three must say STICK:
  1. Right-click this file in VS Code -> "Run Python File"      (tests VS Code's pick)
  2. From the VS Code integrated terminal:
        python which_python.py                                  (tests the terminal PATH)
  3. From PowerShell, outside VS Code:
        .\\python\\python.exe files\\cs-journey\\day01\\which_python.py

Expected last line:  RESULT: STICK  (or STICK - copy)
"""

import sys
from pathlib import Path

exe = Path(sys.executable).resolve()
print("executable :", exe)
print("version    :", sys.version.split()[0])
print("prefix     :", sys.prefix)

# The stick's python always sits in a folder named "python" whose parent is the
# stick root. A stick root is recognisable by its own folder signature.
root = exe.parent.parent
signature = {"pi", "node", "python", "files", "config", "tools"}
found = {p.name.lower() for p in root.iterdir() if p.is_dir()} if root.exists() else set()
on_stick = (exe.parent.name.lower() == "python") and len(signature & found) >= 4
print("stick root :", root, " signature hits:", sorted(signature & found))

# Where did the packages come from? The stick's site-packages.
site = Path(sys.prefix) / "Lib" / "site-packages"
print("site-pkgs  :", site)

has_pandas = True
try:
    import pandas  # noqa: F401
except ImportError:
    has_pandas = False

print("pandas     :", "yes" if has_pandas else "no")

if on_stick:
    print("RESULT: STICK  (the stick's own Python 3.12)")
else:
    print(f"RESULT: NOT THE STICK -> {exe}")
    print("         fix: Ctrl+Shift+P -> Python: Select Interpreter -> Enter interpreter path")
    print("         -> <stick>\\python\\python.exe")

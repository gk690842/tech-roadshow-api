"""
One-time fix for UFD Duniya: TypeError '>=' not supported between 'str' and 'float'
in agent/checklist.py (source-match score check).

Run from the ufd-agent folder:  python fix_checklist.py
- Makes a backup: agent/checklist.py.bak
- Replaces ONLY the source-match line; nothing else in the file is changed
- Checks the file compiles; if not, restores the backup automatically
"""
import os, shutil, py_compile, sys

PATH = os.path.join("agent", "checklist.py")
MARKER = "f >= 0.3 or None"
DONE_TAG = "# UFD-FIX: numeric source score"

if not os.path.exists(PATH):
    sys.exit(f"❌ {PATH} not found. Run this from your ufd-agent folder (cd ~/ufd-agent).")

with open(PATH, encoding="utf-8") as fh:
    lines = fh.readlines()

if any(DONE_TAG in l for l in lines):
    sys.exit("ℹ️  Fix already applied. Nothing changed.")

idx = next((i for i, l in enumerate(lines) if MARKER in l and "out.append" in l), None)
if idx is None:
    sys.exit("❌ Could not find the source-match line. Nothing changed. Send me: sed -n '1,40p' agent/checklist.py")

indent = lines[idx][: len(lines[idx]) - len(lines[idx].lstrip())]
block = [
    DONE_TAG,
    "try:",
    "    f = float(str(f).strip().rstrip('%'))",
    "    if f > 1:",
    "        f = f / 100",
    "except (TypeError, ValueError):",
    "    f = None",
    "if f is None:",
    "    out.append((None, \"Source match score unavailable - compare manually before posting\"))",
    "else:",
    "    out.append((f >= 0.3 or None, f\"Matches the source (score {f:.2f})\" if f >= 0.3 else f\"Low match with source ({f:.2f}) - compare before posting\"))",
]
new = [indent + b + "\n" for b in block]

shutil.copy(PATH, PATH + ".bak")
lines[idx:idx + 1] = new
with open(PATH, "w", encoding="utf-8") as fh:
    fh.writelines(lines)

try:
    py_compile.compile(PATH, doraise=True)
except py_compile.PyCompileError as e:
    shutil.copy(PATH + ".bak", PATH)
    sys.exit(f"❌ Compile check failed, original restored. Details:\n{e}")

print(f"✅ Fixed line {idx + 1} in {PATH}. Backup saved as {PATH}.bak")
print("   Now restart the dashboard: streamlit run dashboard.py")

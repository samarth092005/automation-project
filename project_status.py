import os
import importlib

print("\n📊 PROJECT STATUS CHECK\n" + "-"*30)

# 1. Check project folders
folders = ["src", "data", "logs"]
for folder in folders:
    if os.path.exists(folder):
        print(f"✅ Folder exists: {folder}/")
    else:
        print(f"❌ Folder missing: {folder}/")

print("\n--- Script Status ---")

# 2. Check ETL scripts
scripts = {
    "Extract": "src/extract.py",
    "Transform": "src/transform.py",
    "Load": "src/load.py"
}

for step, path in scripts.items():
    if os.path.exists(path):
        print(f"✅ {step} script present")
    else:
        print(f"❌ {step} script NOT present")

print("\n--- Dependency Check ---")

# 3. Check required libraries
libs = ["pandas", "sqlalchemy"]
for lib in libs:
    try:
        importlib.import_module(lib)
        print(f"✅ Library installed: {lib}")
    except ImportError:
        print(f"❌ Library missing: {lib}")

print("\n--- Final Verdict ---")

# 4. Final decision
if os.path.exists("src/extract.py") and importlib.util.find_spec("pandas"):
    print("⚠️ Project started but ETL not completed")
else:
    print("⏸️ Project is in setup / initial stage")

print("\n----------------------------")

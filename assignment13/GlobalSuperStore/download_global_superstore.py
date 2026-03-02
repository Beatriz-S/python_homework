"""
Download Global Superstore dataset using kagglehub.
Saves CSV(s) into this folder (assignment13/GlobalSuperStore).
Requires: pip install kagglehub
Kaggle credentials: ~/.kaggle/kaggle.json or KAGGLE_API_TOKEN
"""
import os
import shutil
import kagglehub

this_dir = os.path.dirname(os.path.abspath(__file__))

# Download to cache (output_dir must be empty, so we can't use this_dir directly)
path = kagglehub.dataset_download("anandaramg/global-superstore")

# Copy all downloaded files into this folder so the CSV(s) live here
if os.path.isdir(path):
    for name in os.listdir(path):
        src = os.path.join(path, name)
        dst = os.path.join(this_dir, name)
        if os.path.isfile(src):
            shutil.copy2(src, dst)
            print("Copied:", name)
        elif os.path.isdir(src):
            dest_sub = os.path.join(this_dir, name)
            if os.path.exists(dest_sub):
                shutil.rmtree(dest_sub)
            shutil.copytree(src, dest_sub)
            print("Copied dir:", name)

print("Path to dataset files (local):", this_dir)
print("Files in this folder:", [f for f in os.listdir(this_dir) if not f.startswith(".")])

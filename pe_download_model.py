# pe_download_model.py
import os
from huggingface_hub import hf_hub_download
import shutil

# --- Configuration ---
REPO_ID = 'facebook/PE-Core-B16-224' 
MODEL_NAME = 'PE-Core-B16-224'
FILENAME = f'{MODEL_NAME}.pt'

# Ensure this matches the path set in your Dockerfile (ENV HF_HOME)
CACHE_DIR = os.environ.get('HF_HOME') 
# ---------------------

if not CACHE_DIR:
    print("Warning: HF_HOME not set. Using default cache location.")

print(f"Downloading only the weights file: {FILENAME} from {REPO_ID}")

# This downloads the single, large weights file directly to the cache 
# without loading it into memory, solving your OOM issue.
local_path = hf_hub_download(
    repo_id=REPO_ID,
    filename=FILENAME,
    cache_dir=CACHE_DIR,
    # Add token=os.environ.get('HF_TOKEN') if the model is gated/private
)

print(f"Successfully cached {FILENAME} at {local_path}")

## delete the shards
folder_path = "/root/.hf_cache/xet/"

try:
    shutil.rmtree(folder_path)
    print(f"Successfully deleted the folder and its contents at: {folder_path}")
except OSError as e:
    # Handle cases like the folder not existing or permission issues
    print(f"Error: {folder_path} : {e.strerror}")


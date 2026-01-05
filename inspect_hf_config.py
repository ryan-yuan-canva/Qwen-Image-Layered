
from huggingface_hub import hf_hub_download
import json
import os

try:
    # Download model_index.json
    path = hf_hub_download(repo_id="Qwen/Qwen-Image-Layered", filename="model_index.json")
    with open(path, 'r') as f:
        config = json.load(f)
    print("Model Index:", json.dumps(config, indent=2))
except Exception as e:
    print("Error downloading model_index.json:", e)

try:
    # Check for other config files that might indicate the text encoder or captioner
    path = hf_hub_download(repo_id="Qwen/Qwen-Image-Layered", filename="config.json")
    with open(path, 'r') as f:
        config = json.load(f)
    print("Config:", json.dumps(config, indent=2))
except Exception as e:
    print("Error downloading config.json:", e)


from huggingface_hub import list_repo_files

try:
    files = list_repo_files(repo_id="Qwen/Qwen-Image-Layered")
    print("Files in repo:", files)
except Exception as e:
    print(e)

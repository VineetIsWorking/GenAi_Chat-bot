import os
import requests
import urllib3

# Suppress the SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# The essential files for the embedding model
files_to_download = [
    "config.json",
    "model.safetensors",
    "modules.json",
    "sentence_bert_config.json",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "vocab.txt"
]

base_url = "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/main/"
target_folder = "local_model"

# Create a folder for the model
os.makedirs(target_folder, exist_ok=True)

print("Bypassing firewall to download model files...")
for file_name in files_to_download:
    print(f"Downloading {file_name}...")
    response = requests.get(base_url + file_name, verify=False)
    
    if response.status_code == 200:
        with open(os.path.join(target_folder, file_name), "wb") as f:
            f.write(response.content)
    else:
        print(f"Failed to download {file_name}. Status: {response.status_code}")

print("✅ Offline download complete! The model is saved in the 'local_model' folder.")
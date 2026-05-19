import requests
import urllib3
import tiktoken

# 1. Suppress the scary red warnings about insecure requests
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. Hijack requests.get to forcefully disable SSL verification
original_get = requests.get

def unverified_get(*args, **kwargs):
    kwargs['verify'] = False
    return original_get(*args, **kwargs)

requests.get = unverified_get

# 3. Trigger the download!
print("Bypassing corporate proxy to download tiktoken encoding...")
try:
    enc = tiktoken.get_encoding("cl100k_base")
    print("✅ Success! The file is now cached locally.")
except Exception as e:
    print(f"❌ Failed: {e}")
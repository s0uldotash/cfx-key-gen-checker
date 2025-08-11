import random
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# === CONFIG ===
API_URL = "https://keymaster.fivem.net/api/validate"
DELAY_BETWEEN_REQUESTS = 0.1  # seconds between batches or requests if needed
OUTPUT_FILE = "valid_keys.txt"
WORKING_PROXY_FILE = "working_proxies.txt"
KEYS_FILE = "keys.txt"  # File with keys to check
MAX_THREADS = 20  # Number of threads for key validation

def format_proxy(proxy_str):
    if not proxy_str.startswith(("http://", "https://")):
        return "http://" + proxy_str
    return proxy_str

def load_working_proxies():
    with open(WORKING_PROXY_FILE, "r") as f:
        proxies = [format_proxy(line.strip()) for line in f if line.strip()]
    return proxies

def load_keys():
    with open(KEYS_FILE, "r") as f:
        keys = [line.strip() for line in f if line.strip()]
    return keys

def validate_key(key, proxies, max_retries=5):
    attempts = 0
    while attempts < max_retries:
        proxy_str = random.choice(proxies)
        proxy_dict = {
            "http": proxy_str,
            "https": proxy_str
        }
        url = f"{API_URL}/{key}"
        try:
            response = requests.get(url, proxies=proxy_dict, timeout=10)
            if response.status_code == 200 and "grants_token" in response.text:
                print(f"[✅ VALID] {key} via {proxy_str}")
                with open(OUTPUT_FILE, "a") as f:
                    f.write(f"{key}\n")
                return True
            else:
                print(f"[❌ INVALID] {key} via {proxy_str} (status: {response.status_code})")
                return False
        except Exception as e:
            print(f"[⚠️ ERROR] Proxy {proxy_str} failed: {e}, retrying with a new proxy...")
            attempts += 1

    print(f"[❌ FAILED] {key} after {max_retries} retries with different proxies.")
    return False

def run_key_validation():
    proxies = load_working_proxies()
    if not proxies:
        print("[!] No working proxies found in working_proxies.txt")
        return

    keys = load_keys()
    if not keys:
        print(f"[!] No keys found in {KEYS_FILE}")
        return

    print(f"Loaded {len(proxies)} working proxies.")
    print(f"Loaded {len(keys)} keys from {KEYS_FILE}.")
    print(f"Starting validation with multithreading...\n")

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = []
        for key in keys:
            futures.append(executor.submit(validate_key, key, proxies))
            time.sleep(DELAY_BETWEEN_REQUESTS)

        for future in as_completed(futures):
            pass

if __name__ == "__main__":
    try:
        run_key_validation()
    except KeyboardInterrupt:
        print("\n[!] Interrupted by user. Exiting.")

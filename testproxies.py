import requests
from concurrent.futures import ThreadPoolExecutor

PROXY_FILE = "proxies.txt"
WORKING_PROXY_FILE = "working_proxies.txt"
TEST_URL = "https://httpbin.org/ip"
TIMEOUT = 7

def is_https_proxy(proxy):
    proxy_url = f"http://{proxy}"  # many proxies use http scheme for HTTPS proxying
    proxies = {
        "http": proxy_url,
        "https": proxy_url,
    }
    try:
        r = requests.get(TEST_URL, proxies=proxies, timeout=TIMEOUT)
        if r.status_code == 200:
            print(f"[✓] Working HTTPS proxy: {proxy}")
            return proxy
    except Exception as e:
        print(f"[✗] Failed proxy {proxy}: {e}")
    return None

def load_proxies():
    with open(PROXY_FILE, "r") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("0.0.0.0")]

def save_working_proxies(proxies):
    with open(WORKING_PROXY_FILE, "w") as f:
        for p in proxies:
            f.write(p + "\n")

def main():
    proxies = load_proxies()
    print(f"Loaded {len(proxies)} proxies. Testing HTTPS support...")

    with ThreadPoolExecutor(max_workers=50) as executor:
        results = list(executor.map(is_https_proxy, proxies))

    working = [p for p in results if p]
    print(f"\nWorking HTTPS proxies: {len(working)}")

    save_working_proxies(working)

if __name__ == "__main__":
    main()

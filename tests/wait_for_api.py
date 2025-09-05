
import time, os, requests
url = os.environ.get("API_URL", "http://api:8000") + "/health"
for _ in range(60):
    try:
        r = requests.get(url, timeout=1)
        if r.ok:
            print("API is up")
            break
    except Exception:
        pass
    time.sleep(1)
else:
    raise SystemExit("API did not start in time")

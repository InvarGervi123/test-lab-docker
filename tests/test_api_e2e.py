
import os, requests

API_URL = os.environ.get("API_URL", "http://api:8000")

def test_health():
    r = requests.get(f"{API_URL}/health", timeout=3)
    assert r.json() == {"status": "ok"}

def test_echo():
    r = requests.get(f"{API_URL}/echo", params={"q":"hello"}, timeout=3)
    assert r.json() == {"q":"hello"}

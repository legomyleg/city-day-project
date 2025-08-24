import requests

def get_json(url: str, params: dict | None = None) -> dict | list:
    headers = {"User-Agent": "cityday/0.1"}
    response = requests.get(url, params=params, headers=headers, timeout=10)
    if not response.ok:
        snippet = response.text[:200]
        raise RuntimeError(f"GET {url} failed: {response.status_code} - {snippet}")
    try:
        data = response.json()
    except ValueError:
        raise RuntimeError(f"JSON decode error for {url}")
    return data
    
def post_json(url: str, *, headers: dict | None = None, json: dict | None = None) -> dict | list:
    response = requests.post(url, headers=headers, json=json, timeout=10)
    if not response.ok:
        snippet = response.text[:200]
        raise RuntimeError(f"POST {url} failed: {response.status_code} - {snippet}")
    try:
        data = response.json()
    except ValueError:
        raise RuntimeError(f"JSON decode error for {url}")
    return data
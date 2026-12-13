try:
    import requests
except ImportError:
    raise SystemExit("Install the dependency with: pip install -r requirements.txt")

url = input("Enter URL (include https://): ").strip()
try:
    response = requests.get(url, timeout=10)
    print("Status code:", response.status_code)
except requests.RequestException as error:
    print("Request failed:", error)

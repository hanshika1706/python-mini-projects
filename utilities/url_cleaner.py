from urllib.parse import urlsplit, urlunsplit

url = input("Enter URL: ").strip()
parts = urlsplit(url)
clean_url = urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
print(clean_url)

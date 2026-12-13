import ipaddress

candidate = input("IPv4 address: ").strip()
try:
    address = ipaddress.IPv4Address(candidate)
    print("Valid IP:", address)
except ipaddress.AddressValueError:
    print("Invalid IP")

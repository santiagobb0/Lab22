import requests

r = requests.get("https://httpbin.org/get")

data = r.json()

print("IP:")
print(data["origin"])

print("\nHEADERS:")
for clave, valor in data["headers"].items():
    print(f"{clave}: {valor}")

print("\nARGS:")
print(data["args"])
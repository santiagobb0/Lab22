import requests

URL = "https://pokeapi.co/api/v2/pokemon"

params = {
    "limit": 10,
    "offset": 0
}
try:
    response = requests.get(URL, params=params, timeout=5)

    if response.status_code == 200:
        data = response.json()

        print("=" * 20)
        print(" 10 POKÉMON")
        print("=" * 20)

        for i, pokemon in enumerate(data["results"], start=1):
            print(f"{i}. {pokemon['name'].capitalize()}")

    else:
        print("Error HTTP:", response.status_code)

except requests.exceptions.Timeout:
    print("Error: tiempo de espera agotado")

except requests.exceptions.RequestException as e:
    print("Error en la petición:", e)
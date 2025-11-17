import requests
import string
from graph import plot_week
from table import show_temperature_table

cities = {}
id_counter = 0


def add_city(name, lat, lon, tz):
    global id_counter

    cities[id_counter] = {
        "name": name,
        "latitude": lat,
        "longitude": lon,
        "timezone": tz,
    }

    id_counter += 1


def getInfo(city_id):
    return (
        cities[city_id]["name"],
        cities[city_id]["latitude"],
        cities[city_id]["longitude"],
        cities[city_id]["timezone"],
    )


def preload_cities():
    add_city("Lisbon", 38.7223, -9.1393, "Europe/Lisbon")
    add_city("London", 51.5074, -0.1278, "Europe/London")
    add_city("New York", 40.7128, -74.0060, "America/New_York")
    add_city("Tokyo", 35.6895, 139.6917, "Asia/Tokyo")
    add_city("São Paulo", -23.5505, -46.6333, "America/Sao_Paulo")
    add_city("Paris", 48.8566, 2.3522, "Europe/Paris")
    add_city("Sydney", -33.8688, 151.2093, "Australia/Sydney")


def getWeather(city_id):
    name, latitude, longitude, timezone = getInfo(city_id)

    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m&timezone={timezone}"

    response = requests.get(url)
    data = response.json()

    return data, data["current"]["temperature_2m"]


def prettyPrint(data):
    letters = list(string.ascii_lowercase)
    k = 1

    for key, value in data.items():
        if isinstance(value, dict):
            print(f"{k}. key: {key}")

            for i, (inner_key, inner_value) in enumerate(value.items()):
                letra = letters[i] if i < len(letters) else f"({i})"
                print(f"     | {letra}. key: {inner_key} -> value: {inner_value}")
        else:
            print(f"{k}. key: {key} -> value: {value}")

        k += 1


def sort_cities_by_name(cities):
    city_list = list(cities.items())

    for i in range(1, len(city_list)):
        key = city_list[i]
        j = i - 1

        while j >= 0 and city_list[j][1]["name"].lower() > key[1]["name"].lower():
            city_list[j + 1] = city_list[j]
            j -= 1

        city_list[j + 1] = key

    return city_list


def binary_search_city_by_name(sorted_city_list, name):
    name = name.lower()
    low, high = 0, len(sorted_city_list) - 1

    while low <= high:
        mid = (low + high) // 2
        mid_name = sorted_city_list[mid][1]["name"].lower()

        if mid_name == name:
            return sorted_city_list[mid][0]
        if mid_name < name:
            low = mid + 1
        else:
            high = mid - 1

    return None


preload_cities()

city_name = input("Nome da Cidade: ")

sorted_list = sort_cities_by_name(cities)
city_id = binary_search_city_by_name(sorted_list, city_name)

if city_id is None:
    print("Cidade Não Encontrada!")
else:
    totalData, dataWeather = getWeather(city_id)
    prettyPrint(totalData)
    print("Temperatura:", dataWeather)

name, lat, lon, tz = getInfo(city_id)

export = input("Exportar para CSV? (s/n): ").lower() == "s"
show_temperature_table(lat, lon, tz, name, export_csv=export)

show_graph = input("Abrir gráfico do clima? (s/n): ").lower() == "s"
plot_week(lat, lon, tz, name, open_plot=show_graph)

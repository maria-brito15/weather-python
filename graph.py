import requests
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def fetch_hourly_temperature_data(lat, lon, tz):
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=6)

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&start_date={start_date}&end_date={end_date}"
        "&hourly=temperature_2m&current=temperature_2m"
        f"&timezone={tz}"
    )

    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    times = [datetime.fromisoformat(t) for t in data["hourly"]["time"]]
    temps = data["hourly"]["temperature_2m"]

    return times, temps


def configure_plot_style(ax):
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))

    ax.set_ylabel("°C", fontsize=11)

    ax.grid(True, alpha=0.2, linewidth=0.5, color="gray")
    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.tick_params(labelsize=9)


def plot_temperature_data(ax, times, temps):
    ax.plot(times, temps, color="#2E86AB", linewidth=2, alpha=0.9)
    ax.fill_between(times, temps, alpha=0.15, color="#2E86AB")


def set_plot_title(ax, city_name):
    if city_name:
        ax.set_title(f"Temperatura dos Últimos 7 Dias - {city_name}", fontsize=14)
    else:
        ax.set_title("Temperatura dos Últimos 7 Dias", fontsize=14)


def plot_week(lat, lon, tz, city_name, open_plot):
    times, temps = fetch_hourly_temperature_data(lat, lon, tz)

    plt.style.use("default")
    fig, ax = plt.subplots(figsize=(10, 5), dpi=100)

    plot_temperature_data(ax, times, temps)
    configure_plot_style(ax)
    set_plot_title(ax, city_name)

    plt.tight_layout()

    if open_plot:
        plt.show()

    return fig, ax

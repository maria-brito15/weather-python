import requests
import csv
import os
from datetime import datetime, timedelta

DIAS_SEMANA = {
    0: "Segunda",
    1: "Terça",
    2: "Quarta",
    3: "Quinta",
    4: "Sexta",
    5: "Sábado",
    6: "Domingo",
}


def fetch_temperature_data(lat, lon, tz):
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=6)

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&start_date={start_date}&end_date={end_date}"
        "&daily=temperature_2m_max,temperature_2m_min,temperature_2m_mean"
        f"&timezone={tz}"
    )

    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    dates = [datetime.fromisoformat(d) for d in data["daily"]["time"]]

    return {
        "dates": dates,
        "temps_max": data["daily"]["temperature_2m_max"],
        "temps_min": data["daily"]["temperature_2m_min"],
        "temps_mean": data["daily"]["temperature_2m_mean"],
    }


def calculate_statistics(temps_mean, temps_max, temps_min):
    return {
        "avg_temp": sum(temps_mean) / len(temps_mean),
        "max_temp": max(temps_max),
        "min_temp": min(temps_min),
    }


def format_date_row(date, temp_min, temp_mean, temp_max):
    date_formatted = date.strftime("%d/%m/%Y")
    day_name = DIAS_SEMANA[date.weekday()]
    return date_formatted, day_name, temp_min, temp_mean, temp_max


def print_table(city_name, dates, temps_min, temps_mean, temps_max, stats):
    print(f"\n{'=' * 70}")
    print(f"Temperaturas dos Últimos 7 Dias - {city_name}")
    print(f"{'=' * 70}")
    print(
        f"{'Data':<15} {'Dia':<12} {'Mín (°C)':<12} {'Média (°C)':<12} {'Máx (°C)':<12}"
    )
    print(f"{'-' * 70}")

    for i in range(len(dates)):
        date_formatted, day_name, temp_min, temp_mean, temp_max = format_date_row(
            dates[i], temps_min[i], temps_mean[i], temps_max[i]
        )

        print(
            f"{date_formatted:<15} {day_name:<12} {temp_min:<12.1f} {temp_mean:<12.1f} {temp_max:<12.1f}"
        )

    print(f"{'=' * 70}\n")
    print("Estatísticas do Período:")
    print(f"  • Temperatura Média: {stats['avg_temp']:.1f}°C")
    print(f"  • Temperatura Máxima: {stats['max_temp']:.1f}°C")
    print(f"  • Temperatura Mínima: {stats['min_temp']:.1f}°C")
    print()


def export_to_csv(city_name, dates, temps_min, temps_mean, temps_max, stats):
    folder = "temps"
    os.makedirs(folder, exist_ok=True)

    today = datetime.now().strftime("%Y%d%m")

    filename = (
        f"{folder}/{city_name.replace(' ', '_')}_Past7DaysTemperatura_{today}.csv"
    )

    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(
            [
                "Data",
                "Dia da Semana",
                "Temperatura Mínima (°C)",
                "Temperatura Média (°C)",
                "Temperatura Máxima (°C)",
            ]
        )

        for i in range(len(dates)):
            row_data = format_date_row(
                dates[i], temps_min[i], temps_mean[i], temps_max[i]
            )
            writer.writerow(row_data)

        writer.writerow([])
        writer.writerow(["Estatísticas do Período"])
        writer.writerow(["Temperatura Média", f"{stats['avg_temp']:.1f}"])
        writer.writerow(["Temperatura Máxima", f"{stats['max_temp']:.1f}"])
        writer.writerow(["Temperatura Mínima", f"{stats['min_temp']:.1f}"])

    print(f"Dados exportados para: {filename}")
    print()


def show_temperature_table(lat, lon, tz, city_name, export_csv):
    data = fetch_temperature_data(lat, lon, tz)

    stats = calculate_statistics(
        data["temps_mean"], data["temps_max"], data["temps_min"]
    )

    print_table(
        city_name,
        data["dates"],
        data["temps_min"],
        data["temps_mean"],
        data["temps_max"],
        stats,
    )

    if export_csv:
        export_to_csv(
            city_name,
            data["dates"],
            data["temps_min"],
            data["temps_mean"],
            data["temps_max"],
            stats,
        )

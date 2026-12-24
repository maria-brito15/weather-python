# Python weather analysis

[Português](README.md) · **English**

A terminal program that queries the [Open-Meteo API](https://open-meteo.com/), shows a city's current temperature and analyses the last 7 days. It was my first Python project. The interface is in Portuguese.

![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)

## Features

- Current temperature in the chosen city
- Table with minimum, average and maximum for the last 7 days, plus period statistics
- Table export to CSV, in the `temps/` folder
- Line chart of hourly temperature
- City lookup with hand-written insertion sort and binary search

## Tech stack

| Layer | Choice |
|---|---|
| Language | Python 3 |
| Requests | `requests` |
| Chart | `matplotlib` |
| Data | Open-Meteo API, no key required |

## Getting started

```bash
git clone https://github.com/maria-brito15/weather-python.git
cd weather-python
```

```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install requests matplotlib
python api.py
```

Available cities: Lisbon, London, New York, Tokyo, São Paulo, Paris and Sydney.

## Project structure

```
api.py     # main program, cities and current temperature
table.py   # last-7-days table and CSV
graph.py   # temperature chart
```

---

Developed by [Maria Brito](https://dudabrito.netlify.app/)

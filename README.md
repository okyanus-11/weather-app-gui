# Weather App GUI

A responsive desktop weather application built with Python, Tkinter and the [OpenWeatherMap API](https://openweathermap.org/api).

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-Tkinter-444444?style=flat-square" alt="Tkinter GUI">
  <img src="https://img.shields.io/badge/API-OpenWeatherMap-orange?style=flat-square" alt="OpenWeatherMap API">
</p>

## Features

- Search for a city, optionally including a country code such as `London,GB`.
- Switch between Celsius and Fahrenheit.
- Choose Graphite, Midnight or Light themes.
- Customize the accent colour.
- Save theme and accent preferences between launches.
- Run weather requests in a background worker to keep the interface responsive.
- Ignore stale responses when a newer search has already started.

## Requirements

- Python 3.10+
- Tkinter
- An OpenWeatherMap API key

Linux users may need to install their distribution's Tkinter package.

## Quick start

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Add your OpenWeatherMap key to `.env`:

```env
WEATHER_API_KEY=your_api_key_here
```

Keep the real key private and out of version control.

## Run

```bash
python weather_gui.py
```

## Project structure

```text
weather-app-gui/
├── tests/
├── .env.example
├── requirements.txt
└── weather_gui.py
```

## License

See [LICENSE](LICENSE).

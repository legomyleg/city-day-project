from .base import WeatherCurrent
from ..http_utils import get_json

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Cloudy (little change)",
    2: "Cloudy (increasing)",
    3: "Cloudy (decreasing)",
    4: "Smoke/dust",
    5: "Haze",
    10: "Mist",
    11: "Shallow fog (patchy)",
    12: "Shallow fog (continuous)",
    18: "Squalls",
    20: "Drizzle/snow grains",
    21: "Rain",
    22: "Snow",
    23: "Rain & snow",
    24: "Freezing drizzle/rain",
    25: "Rain showers",
    26: "Snow/mixed showers",
    27: "Hail",
    28: "Fog",
    29: "Thunderstorm",
    30: "Dust/sandstorm (slight/mod)",
    31: "Dust/sandstorm (increasing)",
    32: "Dust/sandstorm (decreasing)",
    33: "Severe dust/sandstorm",
    34: "Severe dust/sandstorm (increasing)",
    35: "Severe dust/sandstorm (decreasing)",
    40: "Precip near, not reaching ground",
    41: "Precip near, reaching ground",
    42: "Distant lightning",
    43: "Fog (sky visible)",
    44: "Fog (sky hidden)",
    45: "Fog thicker (sky visible)",
    46: "Fog thicker (sky hidden)",
    47: "Fog thinner (sky visible)",
    48: "Fog thinner (sky hidden)",
    50: "Light drizzle (intermittent)",
    51: "Light drizzle (continuous)",
    52: "Moderate drizzle (intermittent)",
    53: "Moderate drizzle (continuous)",
    54: "Heavy drizzle (intermittent)",
    55: "Heavy drizzle (continuous)",
    56: "Freezing drizzle (light)",
    57: "Freezing drizzle (mod/heavy)",
    58: "Light rain/drizzle",
    59: "Heavy rain/drizzle",
    60: "Light rain (intermittent)",
    61: "Light rain (continuous)",
    62: "Moderate rain (intermittent)",
    63: "Moderate rain (continuous)",
    64: "Heavy rain (intermittent)",
    65: "Heavy rain (continuous)",
    66: "Freezing rain (light)",
    67: "Freezing rain (mod/heavy)",
    68: "Light rain/snow mix",
    69: "Heavy rain/snow mix",
    70: "Light snow/ice pellets (int.)",
    71: "Light snow/ice pellets (cont.)",
    72: "Moderate snow/ice pellets (int.)",
    73: "Moderate snow/ice pellets (cont.)",
    74: "Heavy snow/ice pellets (int.)",
    75: "Heavy snow/ice pellets (cont.)",
    76: "Diamond dust",
    77: "Snow grains",
    78: "Snow crystals (isolated)",
    79: "Ice pellets",
    80: "Light rain showers",
    81: "Mod/heavy rain showers",
    82: "Violent rain showers",
    83: "Light rain/snow showers",
    84: "Heavy rain/snow showers",
    85: "Light snow showers",
    86: "Heavy snow showers",
    87: "Light snow pellet showers",
    88: "Heavy snow pellet showers",
    89: "Light hail shower",
    90: "Heavy hail shower",
    91: "Thunderstorm + light rain",
    92: "Thunderstorm + heavy rain",
    93: "Thunderstorm + light snow/hail",
    94: "Thunderstorm + heavy snow/hail",
    95: "Thunderstorm (rain, light/mod)",
    96: "Thunderstorm (rain, heavy)",
    97: "Thunderstorm (snow mix, light/mod)",
    98: "Thunderstorm (snow mix, heavy)",
    99: "Thunderstorm (hail, light/mod)",
}

class OpenMeteoAdapter:
    def current(self, lat: float, lon: float, **kwargs) -> WeatherCurrent:
        data = get_json(OPEN_METEO_URL, params={
                                                "latitude": lat, 
                                                "longitude": lon, 
                                                "timezone": "auto",
                                                "current": ["temperature_2m", "precipitation", "wind_speed_10m", "weather_code"],
                                                "temperature_unit": "celsius",
                                                "wind_speed_unit": "kmh",
                                                "precipitation_unit": "mm"
                                                })
        
        cur = data.get("current")
        if not cur:
            raise RuntimeError("Open-Meteo missing 'current' block")
        
        timestamp = cur["time"]
        temp_c = cur["temperature_2m"]
        wind_kph = cur["wind_speed_10m"]
        precip_mm = cur.get("precipitation")
        code = cur["weather_code"]
        conditions = WEATHER_CODES.get(code, f"Code {code}")
        
        weather: WeatherCurrent = {
            "timestamp": timestamp,
            "temp_c": temp_c,
            "conditions": conditions,
            "wind_kph": wind_kph,
            "precip_mm": precip_mm,
            "source": "open-meteo"
        }
        
        return weather
        
        
        
        
        
from typing import TypedDict, Literal, List, Dict, Optional, Any

class Place(TypedDict, total=False):
    id: str
    name: str
    address: str
    lat: float
    lon: float
    rating: float
    source: str
    
class Event(TypedDict, total=False):
    id: str
    name: str
    start_time: str
    end_time: str
    venue: str
    lat: float
    lon: float
    price: float
    source: str
    
class WeatherCurrent(TypedDict, total=False):
    timestamp: str
    temp_c: float
    conditions: str
    wind_kph: float
    precip_mm: float
    source: str
    
    
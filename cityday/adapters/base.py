from typing import TypedDict, Protocol, List, Any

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
    
class PlacesAdapter(Protocol):
    def textSearch(self, query: str, *, limit: int = 10, **kwargs: Any) -> List[Place]:
        """Use a query to search for places and return a normalized list of Place dicts.
        Gauranteed keys per item: id, name"""
    def nearbySearch(self, lat: float, lon: float, *, limit: int = 10, **kwargs: Any) -> List[Place]:
        """Use coordinates to search for places and return a normalized list of Place dicts.
        Gauranteed keys per item: id, name"""
        
class EventsAdapter(Protocol):
    def search(self, query: str, *, limit: int = 10, **kwargs: Any) -> List[Event]:
        """Search events and return a list of Event dicts. 
        Gauranteed keys per item: id, name"""

class WeatherAdapter(Protocol):
    def current(self, lat: float, lon: float, **kwargs: Any) -> WeatherCurrent:
        """Find the current weather given coords and return a WeatherCurrent dict.
        Gauranteed keys per item: timestamp, temp_c"""
    
    
from .base import Place
from ..http_utils import post_json
from typing import List
from dotenv import load_dotenv; load_dotenv()
import os

GOOGLE_PLACES_URLS = {
    "TextSearch": "https://places.googleapis.com/v1/places:searchText", 
    "NearbySearch": "https://places.googleapis.com/v1/places:searchNearby"
    }
KEY = os.getenv("GOOGLE_PLACES_API_KEY")


class GooglePlacesAdapter:
    def textSearch(self, query: str, *, limit: int = 10, **kwargs) -> List[Place]:
        headers = {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": KEY,
            "X-Goog-FieldMask": ",".join([
                "places.id",
                "places.displayName",
                "places.formattedAddress",
                "places.location",
                "places.rating"
            ])
        }
        json = {
            "textQuery": query,
            "maxResultCount": limit
        }
        data = post_json(GOOGLE_PLACES_URLS['TextSearch'], headers=headers, json=json)
        
        places = data.get("places")
        if not places:
            raise RuntimeError("Google Places missing 'places' block")
        
        listed_places: List[Place] = []
        
        for place in places:
            place_data: Place = {
                "id": place['id'],
                "name": place['displayName']['text'],
                "address": place["formattedAddress"],
                "lat": place["location"]["latitude"],
                "lon": place["location"]["longitude"],
                "rating": place["rating"],
                "source": "google_places"
            }
            
            listed_places.append(place)
        return listed_places
    
    def nearbySearch(self, lat: int, lon: int, *, limit: int = 10, **kwargs) -> List[Place]:
        headers = {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": KEY,
            "X-Goog-FieldMask": ",".join([
                "places.id",
                "places.displayName",
                "places.formattedAddress",
                "places.location",
                "places.rating",
                "places.types"
            ])
        }
        json = {
            "includedTypes": ["restaurant"],
            "excludedTypes": ["movie_theater", "historical_landmark", "historical_place"],
            "maxResultCount": limit,
            "locationRestriction": {
                "circle": {
                    "center": {
                        "latitude": lat,
                    "longitude": lon
                    },
                    "radius": 4000
                }
            },
            "rankPreference": "POPULARITY"
        }
        data = post_json(GOOGLE_PLACES_URLS["NearbySearch"], headers=headers, json=json)
        
        places = data.get("places")
        if not places:
            raise RuntimeError("Google Places missing 'places' block")
        
        listed_places: List[Place] = []
        
        for place in places:
            place_data: Place = {
                "id": place['id'],
                "name": place['displayName']['text'],
                "address": place["formattedAddress"],
                "lat": place["location"]["latitude"],
                "lon": place["location"]["longitude"],
                "rating": place["rating"],
                "source": "google_places",
                # "types": place["types"]
            }
            listed_places.append(place_data)
        return listed_places
        
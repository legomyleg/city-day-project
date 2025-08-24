from rich import print
from .adapters.weather_open_meteo import OpenMeteoAdapter
from .adapters.places_google_maps import GooglePlacesAdapter

def main():
    data = GooglePlacesAdapter().nearbySearch(38.659253, -121.179027)
    print(data)

if __name__ == "__main__":
    main()
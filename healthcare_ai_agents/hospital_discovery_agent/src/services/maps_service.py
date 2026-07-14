import requests

class MapsService:
    def __init__(self, api_key):
        self.api_key = api_key

    def geocode(self, query):
        url = f"https://atlas.microsoft.com/search/address/json?api-version=1.0&subscription-key={self.api_key}&query={query}"
        response = requests.get(url).json()
        if not response.get("results"):
            return None
        position = response["results"][0]["position"]
        return position["lat"], position["lon"]

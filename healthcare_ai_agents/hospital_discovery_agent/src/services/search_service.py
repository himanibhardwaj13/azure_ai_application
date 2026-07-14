import requests
from src.models.hospital import Hospital

class SearchService:
    def __init__(self, endpoint, index, api_key):
        self.endpoint = endpoint
        self.index = index
        self.api_key = api_key

    def search_hospitals(self, lat, lon, specialty=None, radius_km=50, top=5):
        url = f"{self.endpoint}/indexes/{self.index}/docs?api-version=2021-04-30-Preview"
        headers = {"api-key": self.api_key, "Content-Type": "application/json"}
        query = {
            "search": specialty if specialty else "*",
            "filter": f"geo.distance(location, geography'POINT({lon} {lat})') lt {radius_km*1000}",
            "top": top
        }
        response = requests.post(url, headers=headers, json=query).json()
        hospitals = []
        for doc in response.get("value", []):
            hospitals.append(Hospital(
                name=doc.get("name"),
                rating=doc.get("rating", "N/A"),
                distance_km=doc.get("distance_km", "N/A"),
                address=doc.get("address", "N/A")
            ))
        return hospitals

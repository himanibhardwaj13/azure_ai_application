from src.models.request import DiscoveryRequest
from src.services.maps_service import MapsService
from src.services.search_service import SearchService


class DiscoveryController:
    def __init__(self, maps_service:MapsService, search_service:SearchService):
        self.maps_service = maps_service
        self.search_service = search_service

    def handle_request(self, request: DiscoveryRequest):
        query = request.pincode or request.city
        coords = self.maps_service.geocode(query)
        if not coords:
            return {"hospitals": []}
        lat, lon = coords
        hospitals = self.search_service.search_hospitals(lat, lon, request.specialty)
        return {"hospitals": [h.to_dict() for h in hospitals]}

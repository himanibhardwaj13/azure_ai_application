import unittest
from src.controllers.discovery_controller import DiscoveryController
from src.models.hospital import Hospital
from src.models.request import DiscoveryRequest

class MockMapsService:
    def geocode(self, query):
        return (12.9716, 77.5946)  # Bangalore coords

class MockSearchService:
    def search_hospitals(self, lat, lon, specialty=None, radius_km=50, top=5):
        return [
            Hospital("Apollo Hospital", 4.7, 3.4, "Indiranagar, Bangalore"),
            Hospital("City Heart Hospital", 4.5, 2.1, "MG Road, Bangalore")
        ]

class TestHospitalDiscovery(unittest.TestCase):
    def test_find_by_pincode(self):
        discovery = DiscoveryController(MockMapsService(), MockSearchService())
        request = DiscoveryRequest("560001", specialty="cardiology")
        result= discovery.handle_request(request)
        assert len(result["hospitals"]) == 2
        assert result["hospitals"][0]["name"] == "Apollo Hospital"

if __name__ == "__main__":
    unittest.main()

import json
from load_keys import LoadKeys
from src.models.request import DiscoveryRequest
from controllers.discovery_controller import DiscoveryController
from services import MapsService, SearchService

maps_service = MapsService(LoadKeys.AZURE_MAPS_KEY)
search_service = SearchService(LoadKeys.AZURE_SEARCH_ENDPOINT, LoadKeys.AZURE_SEARCH_INDEX, LoadKeys.AZURE_SEARCH_KEY)
controller = DiscoveryController(maps_service, search_service)
# This is a azure function entry into your agent
def main(req):
    try:
        body = req.get_json()
        request = DiscoveryRequest(
            pincode=body.get("pincode"),
            city=body.get("city"),
            specialty=body.get("specialty")
        )
        result = controller.handle_request(request)
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})
import json
from load_keys import LoadKeys
from services.agent_service import HospitalRecommendationService
from controllers.agent_controller import HospitalRecomendationController

agent_service = HospitalRecommendationService(LoadKeys.AZURE_SEARCH_ENDPOINT, LoadKeys.AZURE_SEARCH_INDEX, LoadKeys.AZURE_SEARCH_KEY)
agent_controller = HospitalRecomendationController(agent_service)
def main(req):
    try:
        body = req.get_json()
        result = agent_controller.get_ranked_recommendation(body)
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})
    
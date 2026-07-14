from services.agent_service import HospitalRecommendationService
class HospitalRecomendationController:
    def __init__(self, service:HospitalRecommendationService):
        self.service = service

    def get_ranked_recommendation(self, query):
        ranked_hospitals = self.service.call_ranked_openai(query)
        return [h.to_dict() for h in ranked_hospitals]
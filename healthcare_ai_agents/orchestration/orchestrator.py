import requests
from load_keys import LoadKeys
# Step 1: Call Hospital Discovery Agent
def call_discovery_agent(query: str):
    url = LoadKeys.API_AGENT_URL+"discover-hospital"   # Discovery Agent endpoint
    payload = {"query": query}
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()   # JSON list of hospitals

# Step 2: Call Hospital Recommendation Agent
def call_recommendation_agent(hospitals: dict):
    url = LoadKeys.API_AGENT_URL+"recommend-hospital"  # Recommendation Agent endpoint
    payload = {"hospitals": hospitals}
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()   # Ranked list with reasons

# Step 3: Orchestrator
def orchestrate(query: str):
    discovery_results = call_discovery_agent(query)
    recommendations = call_recommendation_agent(discovery_results)
    return recommendations

# Example usage
if __name__ == "__main__":
    user_query = "Best cardiology hospital in Bangalore"
    final_output = orchestrate(user_query)
    print(final_output)

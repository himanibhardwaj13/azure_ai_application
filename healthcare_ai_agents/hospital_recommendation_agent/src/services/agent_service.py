import requests
import os
from azure.identity import DefaultAzureCredential
from azure.ai.openai import OpenAIClient

class HospitalRecommendationService:
    def __init__(self, endpoint, index, api_key, openai_endpoint, openai_key, deployment_name):
        self.endpoint = endpoint
        self.index = index
        self.api_key = api_key
        self.openai_endpoint = openai_endpoint
        self.openai_key = openai_key
        self.deployment_name = deployment_name

        # Initialize Azure OpenAI client
        self.openai_client = OpenAIClient(
            endpoint=self.openai_endpoint,
            credential=DefaultAzureCredential()
        )

    def call_ranked_openai(self, query):
        # Step 1: Get hospitals from Cognitive Search
        url = f"{self.endpoint}/indexes/{self.index}/docs/search?api-version=2021-04-30-Preview"
        headers = {"api-key": self.api_key, "Content-Type": "application/json"}
        payload = {"search": query.get("search", ""), "top": query.get("top", 5)}

        response = requests.post(url, headers=headers, json=payload)
        if response.status_code != 200:
            raise Exception(f"Search failed: {response.text}")

        docs = response.json().get("value", [])
        if not docs:
            return []

        # Step 2: Send results to Azure OpenAI for ranking
        hospital_list = "\n".join([
            f"- {doc.get('name')} ({doc.get('specialty')}, rating {doc.get('rating')})"
            for doc in docs
        ])

        prompt = f"""
        You are a healthcare recommendation assistant.
        The user asked: {query.get("search")}
        Here are hospitals from Cognitive Search:
        {hospital_list}

        Rank these hospitals from best to worst based on specialty match and rating.
        Return JSON with fields: name, specialty, rating, reason.
        """

        completion = self.openai_client.get_chat_completions(
            deployment_id=self.deployment_name,
            messages=[{"role": "system", "content": "You are a helpful healthcare assistant."},
                      {"role": "user", "content": prompt}],
            temperature=0.2
        )

        ranked_output = completion.choices[0].message.content
        # Expect JSON string from GPT
        try:
            return json.loads(ranked_output)
        except Exception:
            return [{"error": "Failed to parse OpenAI output", "raw": ranked_output}]

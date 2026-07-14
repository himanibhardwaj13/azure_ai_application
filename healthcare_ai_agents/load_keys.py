from dotenv import load_dotenv
import os

load_dotenv()

class LoadKeys:
    # Hospital discovery agent
    AZURE_MAPS_KEY = os.getenv("AZURE_MAPS_KEY")
    AZURE_SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
    AZURE_SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX")
    AZURE_SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
    API_AGENT_URL = os.getenv('API_AGENT_URL')
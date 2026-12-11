import requests
from src.config import BASE_URL, REQUEST_TIMEOUT

class ApiClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url.rstrip("/")

    def get(self, path):
        response = requests.get(
            f"{self.base_url}{path}",
            timeout=REQUEST_TIMEOUT,
        )
        return response

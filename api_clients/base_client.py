import requests
from config import Config
from utils.logger import log_request, log_response

class BaseClient:
    def __init__(self):
        self.base_url = Config.BASE_URL
        self.session = requests.Session()
        self.session.headers.update(Config.HEADERS)

    def _send_request(self, method, endpoint, payload=None):
        url = f"{self.base_url}{endpoint}"
        log_request(method, url, payload)
        
        response = self.session.request(method, url, json=payload)
        log_response(response)
        
        # We can add global error handling here (e.g., raise exception on 500s)
        return response
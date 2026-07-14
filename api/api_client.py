import requests

class APIClient:

    def __init__(self, base_url, token):
        self.base_url = base_url

    def get_users(self):

        response = requests.get(
            f"{self.base_url}/users?page=1",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

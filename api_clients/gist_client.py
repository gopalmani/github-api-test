from api_clients.base_client import BaseClient

class GistClient(BaseClient):
    
    def create_gist(self, description, public, files):
        payload = {
            "description": description,
            "public": public,
            "files": files
        }
        return self._send_request("POST", "/gists", payload)

    def get_gist(self, gist_id):
        return self._send_request("GET", f"/gists/{gist_id}")

    def delete_gist(self, gist_id):
        return self._send_request("DELETE", f"/gists/{gist_id}")
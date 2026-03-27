import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = "https://api.github.com"
    # To run this, you need a classic GitHub Personal Access Token (PAT) with 'gist' permissions
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "fallback_token_for_demo_purposes")
    HEADERS = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28"
    }
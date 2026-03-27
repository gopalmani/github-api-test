import sys
from loguru import logger

# Remove default handler and add a custom one for clean API formatting
logger.remove()
logger.add(sys.stdout, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{message}</cyan>")

def log_request(method, url, payload=None):
    logger.info(f"REQUEST  => {method.upper()} {url}")
    if payload:
        logger.debug(f"PAYLOAD  => {payload}")

def log_response(response):
    logger.info(f"RESPONSE <= {response.status_code} {response.reason} | Time: {response.elapsed.total_seconds()}s")
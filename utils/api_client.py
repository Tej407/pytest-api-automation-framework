import requests
from utils.logger import get_logger

logger = get_logger()

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_users():
    logger.info("Sending GET request to /users")
    response = requests.get(f"{BASE_URL}/users")
    logger.info(f"Response Status: {response.status_code}")
    return response

def create_post(payload):
    logger.info("Sending POST request to /posts")
    logger.info(f"Payload: {payload}")
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    logger.info(f"Response Status: {response.status_code}")
    return response
from utils.api_client import get_users, create_post
from utils.logger import get_logger

logger = get_logger()

def test_get_users():
    logger.info("Starting test: GET users")

    response = get_users()

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    logger.info("GET users test passed")

def test_create_post(sample_payload):
    logger.info("Starting test: CREATE post")

    response = create_post(sample_payload)

    assert response.status_code == 201
    assert response.json()["title"] == sample_payload["title"]

    logger.info("CREATE post test passed")
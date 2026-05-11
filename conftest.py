import pytest

@pytest.fixture
def sample_payload():
    return {
        "title": "Test Automation",
        "body": "This is a test post",
        "userId": 1
    }
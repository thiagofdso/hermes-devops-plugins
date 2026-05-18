import pytest
import responses
from sonarqube_integration.client import SonarQubeClient

@pytest.fixture
def mocked_responses():
    with responses.RequestsMock() as rsps:
        yield rsps

@pytest.fixture
def client():
    return SonarQubeClient(
        base_url="http://sonar.example.com",
        token="test-token"
    )

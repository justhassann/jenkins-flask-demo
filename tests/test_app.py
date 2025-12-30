import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home(client):
    """Test the home route returns the correct string."""
    rv = client.get('/')
    assert b"Hello, Jenkins!" in rv.data
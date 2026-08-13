import pytest
from app.app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Smart High-Speed Rail Passenger Experience' in response.data
    assert b'Passenger Experience Snapshot' in response.data


def test_passenger_data_is_loaded():
    from app.database import load_passenger_data

    data = load_passenger_data()
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]['route']

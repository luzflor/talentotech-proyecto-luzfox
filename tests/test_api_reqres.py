import requests
import pytest
from utils.logger import logger

# Obtener usuario
@pytest.mark.api
def test_get_user(url_base,header_request):
    logger.info(f"Relizando la solitud GET a {url_base} ")
    response = requests.get(f"{url_base}/2",headers=header_request)

    logger.info(f"Status code: {response.status_code}")
    assert response.status_code == 200

    data = response.json()

    logger.info("Validando el id dentro del usuario")
    assert data["data"]["id"] == 2

    assert len(data['data']) > 0 # al menos un usuario
# Crear usuario
@pytest.mark.api
def test_create_user(url_base,header_request):
    logger.info(f"Relizando la solitud POST a {url_base} ")
    payload={
        "name": "Jose",
        "job": "Profesor"
    }
    response = requests.post(url_base,headers=header_request,json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]

    assert 'id' in data and 'createdAt' in data

# Eliminar usuario
@pytest.mark.api
def test_delete_user(url_base,header_request):
    logger.info(f"Relizando la solitud DELETE a {url_base} ")
    response = requests.delete(f"{url_base}/2",headers=header_request)

    assert response.status_code == 204

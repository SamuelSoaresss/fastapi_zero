from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_root_deve_retornar_ola_mundo():
    #ARRANGE
    client = TestClient(app)
    #ACT
    response = client.get('/')
    #ASSERT
    assert response.json() == {'message': 'olá mundo!'}
    assert response.status_code == HTTPStatus.OK

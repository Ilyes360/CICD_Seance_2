def test_should_return_ok_status_when_calling_django_healthcheck(client):
    # Arrange
    endpoint = "/"

    # Act
    response = client.get(endpoint)

    # Assert
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

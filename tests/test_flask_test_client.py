def test_should_return_ok_status_when_calling_flask_healthcheck(flask_test_client):
    # Arrange
    endpoint = "/health"

    # Act
    response = flask_test_client.get(endpoint)

    # Assert
    assert response.status_code == 200
    assert response.json == {"status": "ok"}

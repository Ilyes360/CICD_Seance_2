def test_flask_test_client_healthcheck(flask_test_client):
    response = flask_test_client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}

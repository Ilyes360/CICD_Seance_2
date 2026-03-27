import pytest
from flask import Flask, jsonify


def create_flask_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health() -> tuple[dict[str, str], int]:
        return jsonify({"status": "ok"}), 200

    return app


def _build_flask_test_client():
    app = create_flask_app()
    return app.test_client()

@pytest.fixture
def flask_test_client():
    return _build_flask_test_client()

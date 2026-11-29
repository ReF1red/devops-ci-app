"""Приложение для проверки CI и деплоя."""

from flask import Flask, jsonify


def create_app():
    """Создаёт приложение."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает состояние приложения."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает сведения о приложении."""
        return jsonify(
            service="devops-ci-app",
            version="1.1.0-Ivanovskii",
            status="running",
        )

    return application


app = create_app()

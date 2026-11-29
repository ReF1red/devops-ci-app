# devops-ci-app

Учебное Flask-приложение для ПР10.

- `/health` — состояние приложения.
- `/` — название и версия.
- CI: Pylint → pytest → сборка → smoke-test.
- После merge в `main` образ публикуется в `ghcr.io/ref1red/devops-ci-app` с тегами SHA и `latest`.

Задание: https://gitverse.ru/dgimatdinov/DevOps_2026/content/master/DEV_10.md

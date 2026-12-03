# Практика API-тестирования: Swagger Petstore

**Цель:** Отработка навыков работы с методами POST и PUT, создание переменных в Postman, работа с локальным окружением (Docker) и анализ JSON-ответов.

## 🛠️ Стек
*   Postman
*   Docker (для обхода региональных блокировок и локального запуска API)
*   Swagger Petstore (v3)

## 📋 Выполненные задачи

1.  **Создание переменных в Postman:**
    *   Создана переменная коллекции `url` со значением `stepik.org` через вкладку *Scripts* с использованием `pm.collectionVariables.set()`.

2.  **Работа с методом POST:**
    *   Создан новый питомец с `id: 111`.
    *   Использован локальный URL `http://localhost:8080/api/v3/pet`.
    *   Тело запроса передано в формате `raw` -> `JSON`.

3.  **Работа с методом PUT:**
    *   Обновлены данные питомца с `id: 111`.
    *   Заменены поля: `category`, `name`, `photoUrls`, `tags`, `status`.

## 🐳 Решение проблемы с блокировкой (Troubleshooting)
Изначально публичный API `petstore.swagger.io` возвращал ошибку **403 Forbidden** из-за региональных ограничений. 
**Решение:** Был развернут локальный Docker-контейнер с Petstore API. Это позволило успешно выполнить все запросы без использования VPN.

## 📸 Артефакты
*   [Коллекция Postman] [petstore_practice_collection.json](https://github.com/user-attachments/files/35788959/petstore_practice_collection.json)
{
  "info": {
    "_postman_id": "88d604f6-6159-4b62-a72b-f229c802e3a6",
    "name": "PET",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
    "_exporter_id": "58637252",
    "_collection_link": "https://go.postman.co/collection/58637252-88d604f6-6159-4b62-a72b-f229c802e3a6?source=collection_link"
  },
  "item": [
    {
      "name": "OK 200: Pet 111",
      "request": {
        "method": "POST",
        "header": [],
        "body": {
          "mode": "raw",
          "raw": "{\r\n  \"id\": 111,\r\n  \"name\": \"AnyName\",\r\n  \"photoUrls\": [\"string\"],\r\n  \"status\": \"available\"\r\n}",
          "options": {
            "raw": {
              "language": "json"
            }
          }
        },
        "url": {
          "raw": "http://localhost:8080/api/v3/pet",
          "protocol": "http",
          "host": [
            "localhost"
          ],
          "port": "8080",
          "path": [
            "api",
            "v3",
            "pet"
          ]
        }
      },
      "response": []
    },
    {
      "name": "OK 200 Pet 111",
      "request": {
        "method": "PUT",
        "header": [],
        "body": {
          "mode": "raw",
          "raw": "{\r\n  \"id\": 111,\r\n  \"category\": {\r\n    \"id\": 2,\r\n    \"name\": \"dogs\"\r\n  },\r\n  \"name\": \"Sharik\",\r\n  \"photoUrls\": [\"stepik.org\"],\r\n  \"tags\": [\r\n    {\r\n      \"id\": 1,\r\n      \"name\": \"cute\"\r\n    }\r\n  ],\r\n  \"status\": \"pending\"\r\n}",
          "options": {
            "raw": {
              "language": "json"
            }
          }
        },
        "url": {
          "raw": "http://localhost:8080/api/v3/pet",
          "protocol": "http",
          "host": [
            "localhost"
          ],
          "port": "8080",
          "path": [
            "api",
            "v3",
            "pet"
          ]
        }
      },
      "response": []
    }
  ]
}
*   Скриншоты успешных ответов
*   <img width="843" height="651" alt="Снимок экрана 2026-12-03 125628" src="https://github.com/user-attachments/assets/d78844fa-6974-43c8-9b27-b48258c64a85" />
*   <img width="841" height="712" alt="Снимок экрана 2026-12-03 125644" src="https://github.com/user-attachments/assets/43f5d546-6ff4-4a2e-ae71-e0b85946340f" />


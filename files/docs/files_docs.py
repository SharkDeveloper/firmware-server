from utils.base_docs import Docs

request_files: Docs = {
    "summary": "Ответ на запрос файла прошивки из списка",
    "description": """
    ```
    Данные запроса передаются в виде URL.
    """,
    "responses": {
        200: {
            "description": "Файл прошивки успешно выдан.",
        },
        400: {
            "description": "Неверные параметры запроса.",
        },
    },
}

from minio import Minio
from io import BytesIO

from urllib3 import BaseHTTPResponse


class MinIOService:
    """
    Класс службы MinIO для взаимодействия с сервером MinIO.
    """

    VALID_FILE_FORMATS = ["dmia"]

    def __init__(
        self,
        access_key: str,
        secret_key: str,
        host: str,
        port: int,
        secure: bool = False,
    ):
        """
        Инициализирует новый экземпляр MinIOService.

        Args:
            secret_key (str): секретный ключ MINIO_ACCESS_KEY.
            access_key (str): ключ доступа MINIO_SECRET_KEY.
            host (str): хост сервера MinIO.
            port (int): порт сервера MinIO.
            secure (bool, optional): использовать безопасное соединение. По умолчанию True.
        """
        endpoint = f"{host}:{port}"
        self.client = Minio(
            endpoint=endpoint,
            access_key=access_key,
            secret_key=secret_key,
            secure=secure,
        )

    def put_object(self, bucket_name: str, object_name: str, data: bytes) -> None:
        """
        Загружает объект в бакет. Если бакета не существует, он будет создан.

        Args:
            bucket_name (str): имя бакета.
            object_name (str): имя объекта.
            data (bytes): данные объекта.
        """
        if not self.client.bucket_exists(bucket_name):
            self.make_bucket(bucket_name)
        existing_objects = self.client.list_objects(bucket_name, prefix=object_name)
        if any(obj.object_name == object_name for obj in existing_objects):
            raise ValueError(f"Объект {object_name} уже существует")
        file_format = object_name.split(".")[-1]
        if file_format not in self.VALID_FILE_FORMATS:
            raise ValueError(f"Неверный формат файла: {file_format}")
        self.client.put_object(bucket_name, object_name, BytesIO(data), len(data))

    def get_object(self, bucket_name: str, object_name: str) -> BaseHTTPResponse:
        """
        Скачивает объект из бакета.

        Args:
            bucket_name (str): имя бакета.
            object_name (str): имя объекта.

        Returns:
            BaseHTTPResponse: данные объекта.
        """
        response = self.client.get_object(bucket_name, object_name)
        return response

            

    def remove_object(self, bucket_name: str, object_name: str) -> None:
        """
        Удаляет объект из бакета.

        Args:
            bucket_name (str): имя бакета.
            object_name (str): имя объекта.
        """
        self.client.remove_object(bucket_name, object_name)

    def make_bucket(self, bucket_name: str, location: str = "ru-central1") -> None:
        """
        Создает новый бакет.

        Args:
            bucket_name (str): имя бакета.
            location (str, optional): расположение бакета. По умолчанию None.
        """
        self.client.make_bucket(bucket_name, location)

    def delete_bucket(self, bucket_name: str) -> None:
        """
        Удаляет бакет.

        Args:
            bucket_name (str): имя бакета.
        """
        self.client.remove_bucket(bucket_name)

    def list_objects(
        self, bucket_name: str, prefix: str = None, recursive: bool = False
    ) -> list:
        """
        Перечисляет объекты в бакете.

        Args:
            bucket_name (str): имя бакета.
            prefix (str, optional): префикс имени объекта. По умолчанию None.
            recursive (bool, optional): перечислять рекурсивно. По умолчанию False.

        Returns:
            list: список объектов.
        """
        return self.client.list_objects(bucket_name, prefix, recursive)

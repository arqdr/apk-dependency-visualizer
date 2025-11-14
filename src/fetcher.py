import urllib.request
import tarfile
from io import BytesIO
import sys


class Fetcher:
    @staticmethod
    def fetch_apkindex(url):
        try:
            apkindex_url = f"{url.rstrip('/')}/APKINDEX.tar.gz"
            print(f"Загружаем APKINDEX из: {apkindex_url}")

            with urllib.request.urlopen(apkindex_url) as response:
                data = response.read()

            with tarfile.open(fileobj=BytesIO(data), mode='r:gz') as tar:
                apkindex_member = tar.getmember('APKINDEX')
                apkindex_file = tar.extractfile(apkindex_member)
                if apkindex_file:
                    content = apkindex_file.read().decode('utf-8')
                    print("APKINDEX успешно загружен и распакован")
                    return content
                else:
                    raise ValueError("Не удалось извлечь APKINDEX из архива")

        except Exception as e:
            print(f"Ошибка при загрузке APKINDEX: {e}", file=sys.stderr)
            sys.exit(1)

    @staticmethod
    def read_test_file(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"Тестовый файл прочитан: {file_path}")
            return content
        except Exception as e:
            print(f"Ошибка при чтении тестового файла: {e}", file=sys.stderr)
            sys.exit(1)
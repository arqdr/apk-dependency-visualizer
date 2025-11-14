# APK Dependency Graph Visualizer

## Общее описание
Инструмент командной строки для анализа и визуализации графа зависимостей пакетов в репозиториях Alpine Linux (APK). Разработан в рамках практикума по конфигурационному управлению.

## Функции и настройки
- Построение полного графа зависимостей пакета (с учетом глубины)
- Обнаружение циклических зависимостей
- Поиск обратных зависимостей (какие пакеты зависят от заданного)
- Визуализация в формате ASCII-дерева
- Генерация Mermaid-диаграмм для последующей визуализации
- Режим тестирования на пользовательских файлах

## Параметры командной строки
- `-p, --package`: Имя анализируемого пакета (обязательный)
- `-r, --repository`: URL репозитория APK или путь к тестовому файлу
- `--test-mode`: Включить режим тестирования (работа с локальным файлом)
- `-v, --version`: Версия пакета (опционально, по умолчанию последняя)
- `--ascii-tree`: Вывести зависимости в виде ASCII-дерева
- `-d, --max-depth`: Максимальная глубина анализа (по умолчанию: 10)
- `--reverse`: Режим вывода обратных зависимостей

## Сборка и запуск
### Зависимости:
- Python 3.8+

### Запуск:
```bash
# Базовая проверка конфигурации (Этап 1)
python src/main.py -p nginx -r https://dl-cdn.alpinelinux.org/alpine/v3.18/main/x86_64/ --max-depth 2

# Построение графа (Этап 3)
python src/main.py -p nginx -r https://dl-cdn.alpinelinux.org/alpine/v3.18/main/x86_64/ --max-depth 3

# Визуализация в ASCII (Этап 5)
python src/main.py -p nginx -r https://dl-cdn.alpinelinux.org/alpine/v3.18/main/x86_64/ --ascii-tree

# Режим тестирования
python src/main.py -p A -r tests/test_data/test_repo.txt --test-mode --ascii-tree

# Обратные зависимости
python src/main.py -p G -r tests/test_data/test_repo.txt --test-mode --reverse --ascii-tree
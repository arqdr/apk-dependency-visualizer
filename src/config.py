import argparse
import sys


class Config:
    def __init__(self):
        self.package = None
        self.repository = None
        self.test_mode = False
        self.version = None
        self.ascii_tree = False
        self.max_depth = 10
        self.reverse = False

    def validate(self):
        errors = []

        if not self.package:
            errors.append("Имя пакета обязательно для указания (--package)")

        if not self.repository:
            errors.append("URL репозитория или путь к файлу обязателен (--repository)")

        if self.max_depth <= 0:
            errors.append("Максимальная глубина должна быть положительным числом")

        if errors:
            for error in errors:
                print(f"Ошибка: {error}", file=sys.stderr)
            sys.exit(1)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description='Инструмент визуализации графа зависимостей APK'
    )

    parser.add_argument('-p', '--package', type=str, required=True, help='Имя анализируемого пакета')
    parser.add_argument('-r', '--repository', type=str, required=True, help='URL репозитория или путь к файлу')
    parser.add_argument('--test-mode', action='store_true', help='Режим работы с тестовым репозиторием')
    parser.add_argument('--version', type=str, help='Версия пакета')
    parser.add_argument('--ascii-tree', action='store_true', help='Вывод в формате ASCII-дерева')
    parser.add_argument('-d', '--max-depth', type=int, default=10, help='Максимальная глубина анализа')
    parser.add_argument('--reverse', action='store_true', help='Режим обратных зависимостей')

    args = parser.parse_args()

    config = Config()
    config.package = args.package
    config.repository = args.repository
    config.test_mode = args.test_mode
    config.version = args.version
    config.ascii_tree = args.ascii_tree
    config.max_depth = args.max_depth
    config.reverse = args.reverse

    config.validate()
    return config


def print_config(config):
    print("Конфигурация приложения:")
    print(f"  Пакет: {config.package}")
    print(f"  Репозиторий: {config.repository}")
    print(f"  Тестовый режим: {config.test_mode}")
    print(f"  Версия: {config.version or 'не указана'}")
    print(f"  ASCII-дерево: {config.ascii_tree}")
    print(f"  Максимальная глубина: {config.max_depth}")
    print(f"  Обратные зависимости: {config.reverse}")
    print("-" * 50)
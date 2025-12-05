import re


class APKParser:
    @staticmethod
    def parse_apkindex_content(content):
        packages = {}
        current_package = {}

        for line in content.split('\n'):
            if not line.strip():
                if current_package and 'P' in current_package:
                    package_name = current_package['P']
                    packages[package_name] = current_package.copy()
                current_package = {}
                continue

            if ':' in line:
                key, value = line.split(':', 1)
                current_package[key] = value.strip()

        if current_package and 'P' in current_package:
            package_name = current_package['P']
            packages[package_name] = current_package.copy()

        print(f"Распаршено пакетов: {len(packages)}")
        return packages

    @staticmethod
    def find_package_dependencies(packages, package_name, version=None):
        if package_name not in packages:
            print(f"Пакет '{package_name}' не найден в репозитории")
            return []

        package_info = packages[package_name]

        if version and 'V' in package_info and package_info['V'] != version:
            print(f"Версия пакета не совпадает: ожидалось {version}, найдено {package_info['V']}")
            return []

        dependencies = []
        if 'D' in package_info and package_info['D']:
            deps = package_info['D'].split()
            for dep in deps:
                clean_dep = re.split(r'[=<>!]', dep)[0]
                if clean_dep and clean_dep not in dependencies:
                    dependencies.append(clean_dep)

        print(f"Найдено зависимостей для '{package_name}': {len(dependencies)}")
        return dependencies

    @staticmethod
    def parse_test_repository(content):
        dependencies = {}

        for line in content.split('\n'):
            line = line.strip()
            if not line or ':' not in line:
                continue

            package, deps_str = line.split(':', 1)
            package = package.strip()

            deps = [dep.strip() for dep in deps_str.split(',') if dep.strip()]
            dependencies[package] = deps

        print(f"Тестовый репозиторий: {len(dependencies)} пакетов")
        return dependencies
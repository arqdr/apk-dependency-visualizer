#!/usr/bin/env python3
import sys
import os

# Добавляем текущую папку в путь Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from config import parse_arguments, print_config
    from fetcher import Fetcher
    from parser import APKParser
    from graph import DependencyGraph
    from visualizer import Visualizer

    print("=== ЭТАП 5: ВИЗУАЛИЗАЦИЯ ===")

    # Парсим аргументы
    config = parse_arguments()
    print_config(config)

    # Создаем анализатор и граф
    analyzer = APKParser()
    graph = DependencyGraph()
    visualizer = Visualizer()


    # Функция для получения зависимостей
    def get_dependencies(package):
        if config.test_mode:
            content = Fetcher.read_test_file(config.repository)
            packages_data = analyzer.parse_test_repository(content)
            return packages_data.get(package, [])
        else:
            content = Fetcher.fetch_apkindex(config.repository)
            packages_data = analyzer.parse_apkindex_content(content)
            return analyzer.find_package_dependencies(packages_data, package, config.version)


    # Функция для получения обратных зависимостей
    def get_reverse_dependencies(package):
        if config.test_mode:
            content = Fetcher.read_test_file(config.repository)
            packages_data = analyzer.parse_test_repository(content)
            reverse_deps = []
            for pkg_name, deps in packages_data.items():
                if package in deps:
                    reverse_deps.append(pkg_name)
            return reverse_deps
        else:
            content = Fetcher.fetch_apkindex(config.repository)
            packages_data = analyzer.parse_apkindex_content(content)
            reverse_deps = []
            for pkg_name, pkg_info in packages_data.items():
                deps = analyzer.find_package_dependencies(packages_data, pkg_name)
                if package in deps:
                    reverse_deps.append(pkg_name)
            return reverse_deps


    if config.reverse:
        # РЕЖИМ ОБРАТНЫХ ЗАВИСИМОСТЕЙ
        print(f"\n🔍 Ищем обратные зависимости для '{config.package}'...")
        reverse_deps = graph.find_reverse_dependencies(config.package, get_reverse_dependencies, config.max_depth)

        if config.ascii_tree:
            print(f"\n🌳 Обратные зависимости в виде ASCII-дерева:")
            ascii_tree = visualizer.generate_reverse_ascii_tree(reverse_deps, config.package, config.max_depth)
            print(ascii_tree)
        else:
            print(f"\n📦 Обратные зависимости пакета '{config.package}':")
            if reverse_deps:
                for pkg, rev_deps in reverse_deps.items():
                    if rev_deps:
                        print(f"  {pkg} <- {', '.join(rev_deps)}")
            else:
                print("  (нет обратных зависимостей)")

    else:
        # РЕЖИМ ПРЯМЫХ ЗАВИСИМОСТЕЙ
        print(f"\n🔍 Строим граф зависимостей для '{config.package}' (глубина: {config.max_depth})...")
        dependencies = graph.build_dependency_graph(config.package, get_dependencies, config.max_depth)

        if config.ascii_tree:
            print(f"\n🌳 Зависимости в виде ASCII-дерева:")
            ascii_tree = visualizer.generate_ascii_tree(dependencies, config.package, config.max_depth)
            print(ascii_tree)
        else:
            print(f"\n📊 Mermaid-диаграмма зависимостей:")
            mermaid_graph = visualizer.generate_mermaid_graph(dependencies, config.package)
            print(mermaid_graph)
            print("\n💡 Скопируйте этот код на https://mermaid.live для визуализации")

        if graph.has_cycles():
            print(f"\n⚠️  Обнаружены циклические зависимости:")
            for cycle in graph.get_cycles():
                print(f"   - {' -> '.join(cycle)} -> ...")

    print(f"\n✅ Этап 5 завершен!")

except Exception as e:
    print(f"❌ Ошибка: {e}")
    import traceback

    traceback.print_exc()
    sys.exit(1)
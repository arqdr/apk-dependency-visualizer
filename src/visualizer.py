from typing import Dict, List, Set
from collections import deque


class Visualizer:
    @staticmethod
    def generate_mermaid_graph(dependencies: Dict[str, List[str]], start_package: str = None) -> str:
        """
        Генерация Mermaid-диаграммы.
        """
        lines = ["graph TD"]

        # Сбор всех ребер
        edges = set()
        for package, deps in dependencies.items():
            for dep in deps:
                edges.add((package, dep))

        # Добавление ребер
        for from_node, to_node in sorted(edges):
            lines.append(f"    {from_node} --> {to_node}")

        # Выделение начального пакета
        if start_package:
            lines.append(f"    style {start_package} fill:#f9f,stroke:#333,stroke-width:2px")

        return "\n".join(lines)

    @staticmethod
    def generate_ascii_tree(dependencies: Dict[str, List[str]], start_package: str, max_depth: int = 10) -> str:
        """
        ФИНАЛЬНАЯ версия ASCII-дерева.
        """
        result = []

        def build_tree(package, depth=0, prefix="", is_last=True, visited=None):
            if visited is None:
                visited = set()

            if depth > max_depth or package in visited:
                return

            visited.add(package)

            # Добавляем текущий пакет
            if depth == 0:
                result.append(package)
            else:
                connector = "+-- " if is_last else "|-- "
                result.append(prefix + connector + package)

            # Обрабатываем зависимости
            if package in dependencies and depth < max_depth:
                deps = dependencies[package]
                new_prefix = prefix + ("    " if is_last else "|   ")

                for i, dep in enumerate(deps):
                    is_last_dep = (i == len(deps) - 1)
                    build_tree(dep, depth + 1, new_prefix, is_last_dep, visited.copy())

        build_tree(start_package)
        return "\n".join(result)

    @staticmethod
    def generate_reverse_ascii_tree(reverse_deps: Dict[str, List[str]], target_package: str,
                                    max_depth: int = 10) -> str:
        """
        ФИНАЛЬНАЯ версия ASCII-дерева для обратных зависимостей.
        """
        result = []

        def build_tree(package, depth=0, prefix="", is_last=True, visited=None):
            if visited is None:
                visited = set()

            if depth > max_depth or package in visited:
                return

            visited.add(package)

            # Добавляем текущий пакет
            if depth == 0:
                result.append(package)
            else:
                connector = "+-- " if is_last else "|-- "
                result.append(prefix + connector + package)

            # Обрабатываем обратные зависимости
            if package in reverse_deps and depth < max_depth:
                rev_deps = reverse_deps[package]
                new_prefix = prefix + ("    " if is_last else "|   ")

                for i, rev_dep in enumerate(rev_deps):
                    is_last_dep = (i == len(rev_deps) - 1)
                    build_tree(rev_dep, depth + 1, new_prefix, is_last_dep, visited.copy())

        build_tree(target_package)
        return "\n".join(result)
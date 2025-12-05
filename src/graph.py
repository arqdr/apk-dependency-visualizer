from collections import deque
from typing import Dict, List, Set


class DependencyGraph:
    def __init__(self):
        self.dependencies = {}
        self.reverse_dependencies = {}
        self.visited = set()
        self.cycles = []

    def build_dependency_graph(self, start_package, get_dependencies_func, max_depth=10):
        self.dependencies = {}
        self.visited = set()
        self.cycles = []

        queue = deque([(start_package, 0, [start_package])])

        while queue:
            current_package, depth, path = queue.popleft()

            print(f"Обрабатываем: {current_package}, путь: {' -> '.join(path)}")

            # Пропускаем если уже посещали (но проверяем циклы)
            if current_package in self.visited:
                # Проверяем цикл даже для посещенных пакетов
                if current_package in path[:-1]:
                    cycle_start = path.index(current_package)
                    cycle = path[cycle_start:]
                    cycle_str = ' -> '.join(cycle)
                    if cycle_str not in [' -> '.join(c) for c in self.cycles]:
                        self.cycles.append(cycle)
                        print(f"⚠️  ОБНАРУЖЕН ЦИКЛ: {cycle_str}")
                continue

            self.visited.add(current_package)

            if depth >= max_depth:
                self.dependencies[current_package] = []
                print(f"  Достигнута максимальная глубина")
                continue

            # Получаем зависимости
            deps = get_dependencies_func(current_package)
            self.dependencies[current_package] = deps
            print(f"  Зависимости: {deps}")

            # Обновляем обратные зависимости
            for dep in deps:
                if dep not in self.reverse_dependencies:
                    self.reverse_dependencies[dep] = []
                if current_package not in self.reverse_dependencies[dep]:
                    self.reverse_dependencies[dep].append(current_package)

            # Добавляем зависимости в очередь
            for dep in deps:
                new_path = path + [dep]

                # Проверяем цикл ПЕРЕД добавлением в очередь
                if dep in new_path[:-1]:
                    cycle_start = new_path.index(dep)
                    cycle = new_path[cycle_start:]
                    cycle_str = ' -> '.join(cycle)
                    if cycle_str not in [' -> '.join(c) for c in self.cycles]:
                        self.cycles.append(cycle)
                        print(f"⚠️  ОБНАРУЖЕН ЦИКЛ: {cycle_str}")
                    continue  # Не добавляем в очередь если цикл

                if dep not in self.visited:
                    queue.append((dep, depth + 1, new_path))

        print(f"Построен граф: {len(self.dependencies)} пакетов, {len(self.cycles)} циклов")
        return self.dependencies

    def find_reverse_dependencies(self, package, get_reverse_deps_func, max_depth=10):
        reverse_graph = {}
        visited = set()
        queue = deque([(package, 0)])

        while queue:
            current_package, depth = queue.popleft()

            if current_package in visited or depth > max_depth:
                continue

            visited.add(current_package)

            reverse_deps = get_reverse_deps_func(current_package)
            reverse_graph[current_package] = reverse_deps

            for rev_dep in reverse_deps:
                if rev_dep not in visited:
                    queue.append((rev_dep, depth + 1))

        return reverse_graph

    def get_cycles(self):
        return self.cycles

    def has_cycles(self):
        return len(self.cycles) > 0
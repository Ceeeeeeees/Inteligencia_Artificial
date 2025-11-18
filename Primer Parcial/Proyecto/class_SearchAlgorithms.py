import graphviz
from collections import deque

class SearchAlgorithm:
    """Clase base para algoritmos de búsqueda"""
    def __init__(self, board, agent, graphname):
        self.board = board
        self.agent = agent
        self.explored_nodes = set()
        self.paths_to_nodes = {}
        self.graph = graphviz.Digraph(graphname)

    def get_neighbors(self, node):
        """Obtiene los vecinos válidos de un nodo"""
        neighbors = []
        x, y = node
        movements = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # arriba, abajo, izquierda, derecha

        for dx, dy in movements:
            new_x, new_y = x + dx, y + dy
            new_node = (new_x, new_y)

            if self.is_valid_neighbor(new_node):
                neighbors.append(new_node)

        return neighbors

    def is_valid_neighbor(self, neighbor):
        """Verifica si un vecino es válido"""
        x, y = neighbor
        if 0 <= x < len(self.board.board_data) and 0 <= y < len(self.board.board_data[0]):
            cell_type = self.board.get_cell_value(neighbor)[1]
            if cell_type == 0:
                return False
            return True
        return False

    def render_decision_tree(self, graphname):
        """Renderiza el árbol de decisión como PDF"""
        return self.graph.render(graphname, view=True, format='pdf', engine='dot')


class DFS(SearchAlgorithm):
    """Depth-First Search (Búsqueda en Profundidad)"""

    def dfs_search(self, start, goal):
        """
        Implementa DFS para buscar un camino desde start hasta goal

        Args:
            start: Posición inicial (tupla)
            goal: Posición objetivo (tupla)

        Returns:
            Lista con el camino encontrado o None si no hay camino
        """
        stack = [tuple(start)]
        came_from = {}
        came_from[tuple(start)] = None

        self.graph.node(
            str(start),
            label=f'Inicio: {start}',
            color='green',
            style='filled'
        )

        while stack:
            current = stack.pop()

            # Agregar nodo al grafo
            self.graph.node(
                str(current),
                label=f'Pos: {current}\nExplorado por DFS'
            )

            if current == tuple(goal):
                # Reconstruir el camino
                path = [current]
                while came_from[current] is not None:
                    current = came_from[current]
                    path.insert(0, current)

                self.paths_to_nodes[tuple(goal)] = path

                # Marcar el camino final en el grafo
                for i in range(len(path) - 1):
                    self.graph.edge(str(path[i]), str(path[i+1]), color='red', penwidth='2')

                return path

            if current not in self.explored_nodes:
                self.explored_nodes.add(current)

                # Explorar vecinos
                for neighbor in self.get_neighbors(list(current)):
                    if neighbor not in self.explored_nodes and neighbor not in came_from:
                        stack.append(neighbor)
                        came_from[neighbor] = current

                        # Agregar arista al grafo
                        self.graph.edge(str(current), str(neighbor))

        return None  # No se encontró camino


class BFS(SearchAlgorithm):
    """Breadth-First Search (Búsqueda en Amplitud)"""

    def bfs_search(self, start, goal):
        """
        Implementa BFS para buscar un camino desde start hasta goal

        Args:
            start: Posición inicial (tupla)
            goal: Posición objetivo (tupla)

        Returns:
            Lista con el camino encontrado o None si no hay camino
        """
        queue = deque([tuple(start)])
        came_from = {}
        came_from[tuple(start)] = None

        self.graph.node(
            str(start),
            label=f'Inicio: {start}',
            color='green',
            style='filled'
        )

        while queue:
            current = queue.popleft()

            # Agregar nodo al grafo
            self.graph.node(
                str(current),
                label=f'Pos: {current}\nExplorado por BFS'
            )

            if current == tuple(goal):
                # Reconstruir el camino
                path = [current]
                while came_from[current] is not None:
                    current = came_from[current]
                    path.insert(0, current)

                self.paths_to_nodes[tuple(goal)] = path

                # Marcar el camino final en el grafo
                for i in range(len(path) - 1):
                    self.graph.edge(str(path[i]), str(path[i+1]), color='blue', penwidth='2')

                return path

            if current not in self.explored_nodes:
                self.explored_nodes.add(current)

                # Explorar vecinos
                for neighbor in self.get_neighbors(list(current)):
                    if neighbor not in self.explored_nodes and neighbor not in came_from:
                        queue.append(neighbor)
                        came_from[neighbor] = current

                        # Agregar arista al grafo
                        self.graph.edge(str(current), str(neighbor))

        return None  # No se encontró camino


class ComparisonTable:
    """Clase para comparar el rendimiento de diferentes algoritmos"""

    @staticmethod
    def compare_algorithms(board, agent, start, goal):
        """
        Compara A*, DFS y BFS en términos de:
        - Longitud del camino
        - Nodos explorados
        - Tiempo de ejecución

        Returns:
            Diccionario con las estadísticas de cada algoritmo
        """
        from class_Astar import AStar
        import time

        results = {}

        # Probar A*
        astar = AStar(board, agent, "comparison_astar")
        start_time = time.time()
        astar_path = astar.astar_search(start, goal)
        astar_time = time.time() - start_time

        results['A*'] = {
            'path_length': len(astar_path) if astar_path else 0,
            'nodes_explored': len(astar.explored_nodes),
            'time': astar_time,
            'path': astar_path
        }

        # Probar DFS
        dfs = DFS(board, agent, "comparison_dfs")
        start_time = time.time()
        dfs_path = dfs.dfs_search(start, goal)
        dfs_time = time.time() - start_time

        results['DFS'] = {
            'path_length': len(dfs_path) if dfs_path else 0,
            'nodes_explored': len(dfs.explored_nodes),
            'time': dfs_time,
            'path': dfs_path
        }

        # Probar BFS
        bfs = BFS(board, agent, "comparison_bfs")
        start_time = time.time()
        bfs_path = bfs.bfs_search(start, goal)
        bfs_time = time.time() - start_time

        results['BFS'] = {
            'path_length': len(bfs_path) if bfs_path else 0,
            'nodes_explored': len(bfs.explored_nodes),
            'time': bfs_time,
            'path': bfs_path
        }

        return results

    @staticmethod
    def print_comparison(results):
        """Imprime una tabla comparativa de los resultados"""
        print("\n" + "="*70)
        print("COMPARACIÓN DE ALGORITMOS DE BÚSQUEDA")
        print("="*70)
        print(f"{'Algoritmo':<15} {'Longitud':<15} {'Nodos':<15} {'Tiempo (s)':<15}")
        print("-"*70)

        for algo_name, stats in results.items():
            print(f"{algo_name:<15} {stats['path_length']:<15} "
                  f"{stats['nodes_explored']:<15} {stats['time']:<15.6f}")

        print("="*70)

        # Determinar el mejor en cada categoría
        best_path = min(results.items(), key=lambda x: x[1]['path_length'] if x[1]['path_length'] > 0 else float('inf'))
        best_nodes = min(results.items(), key=lambda x: x[1]['nodes_explored'])
        best_time = min(results.items(), key=lambda x: x[1]['time'])

        print(f"\n📏 Camino más corto: {best_path[0]} ({best_path[1]['path_length']} pasos)")
        print(f"🔍 Menos nodos explorados: {best_nodes[0]} ({best_nodes[1]['nodes_explored']} nodos)")
        print(f"⚡ Más rápido: {best_time[0]} ({best_time[1]['time']:.6f} segundos)")
        print("="*70 + "\n")

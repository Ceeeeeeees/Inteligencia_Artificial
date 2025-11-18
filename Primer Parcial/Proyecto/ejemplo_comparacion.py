#!/usr/bin/env python3
"""
Script de ejemplo para comparar algoritmos A*, DFS y BFS

Este script muestra cómo usar la clase ComparisonTable para
comparar el rendimiento de diferentes algoritmos de búsqueda.
"""

from class_Map import Board
from class_Agent import Human, Octopus
from class_SearchAlgorithms import ComparisonTable

def main():
    print("\n" + "="*70)
    print("DEMOSTRACIÓN: Comparación de Algoritmos de Búsqueda")
    print("="*70 + "\n")

    # Configuración del mapa
    TEMPLE = (10, 2)
    KEY = (7, 13)
    PORTAL = (10, 9)
    HUMAN_START = (7, 2)
    OCTOPUS_START = (13, 11)
    archivo_tablero = "./board1.txt"

    print("📋 Configuración:")
    print(f"   Mapa: {archivo_tablero}")
    print(f"   Inicio Humano: {HUMAN_START}")
    print(f"   Inicio Pulpo: {OCTOPUS_START}")
    print(f"   Llave: {KEY}")
    print(f"   Templo: {TEMPLE}")
    print(f"   Portal: {PORTAL}\n")

    # Crear mapas y agentes
    print("🔧 Inicializando mapas y agentes...\n")
    mapaH = Board(archivo_tablero, HUMAN_START, KEY, PORTAL, TEMPLE)
    mapaO = Board(archivo_tablero, OCTOPUS_START, KEY, PORTAL, TEMPLE)

    agent_human = Human(mapaH)
    agent_octopus = Octopus(mapaO)

    # Comparación 1: Humano hacia la llave
    print("\n" + "🔍 COMPARACIÓN 1: Humano → Llave")
    print("-" * 70)
    results_h_key = ComparisonTable.compare_algorithms(
        mapaH, agent_human, HUMAN_START, KEY
    )
    ComparisonTable.print_comparison(results_h_key)

    # Comparación 2: Pulpo hacia la llave
    print("\n" + "🔍 COMPARACIÓN 2: Pulpo → Llave")
    print("-" * 70)
    results_o_key = ComparisonTable.compare_algorithms(
        mapaO, agent_octopus, OCTOPUS_START, KEY
    )
    ComparisonTable.print_comparison(results_o_key)

    # Comparación 3: Desde llave hasta templo
    print("\n" + "🔍 COMPARACIÓN 3: Llave → Templo (usando mapa del humano)")
    print("-" * 70)
    # Crear nuevo mapa con inicio en la llave
    mapaH_key = Board(archivo_tablero, KEY, KEY, PORTAL, TEMPLE)
    agent_h_key = Human(mapaH_key)
    results_key_temple = ComparisonTable.compare_algorithms(
        mapaH_key, agent_h_key, KEY, TEMPLE
    )
    ComparisonTable.print_comparison(results_key_temple)

    # Resumen final
    print("\n" + "="*70)
    print("📊 RESUMEN DE OBSERVACIONES")
    print("="*70)
    print("""
1. A* (A-Star):
   ✅ Encuentra siempre el camino óptimo
   ✅ Eficiente gracias a la heurística
   ✅ Explora menos nodos que DFS y BFS
   ℹ️  Usa la distancia Manhattan como heurística

2. DFS (Depth-First Search):
   ⚠️  No garantiza el camino más corto
   ⚠️  Puede explorar muchos nodos innecesarios
   ✅ Usa menos memoria que BFS
   ℹ️  Útil cuando hay muchas soluciones

3. BFS (Breadth-First Search):
   ✅ Garantiza el camino más corto (sin pesos)
   ⚠️  No considera los costos de terreno
   ⚠️  Puede explorar muchos nodos
   ℹ️  Explora nivel por nivel

CONCLUSIÓN:
Para este problema con costos de terreno variables, A* es el algoritmo
más apropiado ya que considera tanto la distancia como el costo real
del camino.
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

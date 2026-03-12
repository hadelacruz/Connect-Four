
import time
import pandas as pd
from typing import Dict, List
from game_board import ConnectFourBoard
from minimax import get_best_move_minimax, MinimaxStats
from alpha_beta import get_best_move_alpha_beta, AlphaBetaStats


class PerformanceComparison:
    
    def __init__(self):
        self.results = []
    
    def compare_algorithms(
        self,
        board: ConnectFourBoard,
        depth: int,
        test_name: str = "Test"
    ) -> Dict:

        print(f"\n{'='*60}")
        print(f"  {test_name}")
        print(f"{'='*60}")
        print(f"Profundidad de búsqueda: {depth}")
        print("\nTablero:")
        print(board)
        print()
        
        # Ejecutar Minimax
        print("Ejecutando Minimax puro...")
        minimax_stats = MinimaxStats()
        start_time = time.time()
        minimax_col, minimax_value, minimax_stats = get_best_move_minimax(
            board, depth, minimax_stats
        )
        minimax_time = time.time() - start_time
        
        print(f"\n--- Resultados Minimax ---")
        print(f"Mejor columna: {minimax_col}")
        print(f"Valor: {minimax_value}")
        print(f"Tiempo: {minimax_time:.4f} segundos")
        print(minimax_stats)
        
        # Ejecutar Alpha-Beta
        print("\n" + "-"*60)
        print("Ejecutando Alpha-Beta...")
        alphabeta_stats = AlphaBetaStats()
        start_time = time.time()
        alphabeta_col, alphabeta_value, alphabeta_stats = get_best_move_alpha_beta(
            board, depth, alphabeta_stats
        )
        alphabeta_time = time.time() - start_time
        
        print(f"\n--- Resultados Alpha-Beta ---")
        print(f"Mejor columna: {alphabeta_col}")
        print(f"Valor: {alphabeta_value}")
        print(f"Tiempo: {alphabeta_time:.4f} segundos")
        print(alphabeta_stats)
        
        # Calcular mejoras
        nodes_reduction = (
            (minimax_stats.nodes_explored - alphabeta_stats.nodes_explored) /
            minimax_stats.nodes_explored * 100
        )
        time_reduction = (
            (minimax_time - alphabeta_time) / minimax_time * 100
        )
        
        print(f"\n{'='*60}")
        print("  COMPARACIÓN")
        print(f"{'='*60}")
        print(f"Reducción de nodos explorados: {nodes_reduction:.2f}%")
        print(f"Reducción de tiempo: {time_reduction:.2f}%")
        print(f"Ramas podadas por Alpha-Beta: {alphabeta_stats.pruned_branches}")
        print(f"{'='*60}\n")
        
        # Guardar resultados
        result = {
            'test_name': test_name,
            'depth': depth,
            'minimax_col': minimax_col,
            'minimax_value': minimax_value,
            'minimax_nodes': minimax_stats.nodes_explored,
            'minimax_time': minimax_time,
            'alphabeta_col': alphabeta_col,
            'alphabeta_value': alphabeta_value,
            'alphabeta_nodes': alphabeta_stats.nodes_explored,
            'alphabeta_time': alphabeta_time,
            'alphabeta_pruned': alphabeta_stats.pruned_branches,
            'nodes_reduction_pct': nodes_reduction,
            'time_reduction_pct': time_reduction
        }
        
        self.results.append(result)
        return result
    
    def get_results_dataframe(self) -> pd.DataFrame:

        return pd.DataFrame(self.results)
    
    def print_summary(self):
        if not self.results:
            print("No hay resultados para mostrar")
            return
        
        df = self.get_results_dataframe()
        
        print("\n" + "="*80)
        print("  RESUMEN DE RENDIMIENTO")
        print("="*80)
        
        print(f"\nNúmero de tests ejecutados: {len(self.results)}")
        print(f"\nReducción promedio de nodos: {df['nodes_reduction_pct'].mean():.2f}%")
        print(f"Reducción promedio de tiempo: {df['time_reduction_pct'].mean():.2f}%")
        print(f"\nTotal de ramas podadas (Alpha-Beta): {df['alphabeta_pruned'].sum()}")
        
        print("\n" + "-"*80)
        print("Detalles por test:")
        print("-"*80)
        
        for _, row in df.iterrows():
            print(f"\n{row['test_name']} (Profundidad: {row['depth']})")
            print(f"  Minimax:    {row['minimax_nodes']:,} nodos, {row['minimax_time']:.4f}s")
            print(f"  Alpha-Beta: {row['alphabeta_nodes']:,} nodos, {row['alphabeta_time']:.4f}s")
            print(f"  Mejora:     {row['nodes_reduction_pct']:.2f}% nodos, {row['time_reduction_pct']:.2f}% tiempo")


def create_test_boards() -> List[tuple]:
    test_cases = []
    
    # Test 1: Tablero vacío
    board1 = ConnectFourBoard()
    test_cases.append(("Tablero Vacío", board1))
    
    # Test 2: Tablero con algunas piezas
    board2 = ConnectFourBoard()
    board2.drop_piece(0, 3, 1)  # Jugador 1
    board2.drop_piece(1, 3, 2)  # Jugador 2
    board2.drop_piece(0, 2, 1)  # Jugador 1
    board2.drop_piece(0, 4, 2)  # Jugador 2
    test_cases.append(("Inicio de Juego", board2))
    
    # Test 3: Juego en progreso
    board3 = ConnectFourBoard()
    moves = [(0, 3, 1), (1, 3, 2), (0, 2, 1), (0, 4, 2),
             (1, 2, 1), (1, 4, 2), (0, 1, 1), (0, 5, 2)]
    for row, col, piece in moves:
        board3.drop_piece(row, col, piece)
    test_cases.append(("Juego en Progreso", board3))
    
    # Test 4: Situación crítica (jugador 2 puede ganar)
    board4 = ConnectFourBoard()
    board4.drop_piece(0, 0, 2)
    board4.drop_piece(0, 1, 2)
    board4.drop_piece(0, 2, 2)
    board4.drop_piece(0, 4, 1)
    board4.drop_piece(1, 4, 1)
    board4.drop_piece(2, 4, 1)
    test_cases.append(("Situación Crítica - IA puede ganar", board4))
    
    # Test 5: Tablero más complejo
    board5 = ConnectFourBoard()
    moves = [(0, 3, 1), (0, 2, 2), (0, 4, 1), (0, 1, 2),
             (1, 3, 1), (1, 2, 2), (1, 4, 1), (1, 5, 2),
             (2, 3, 1), (0, 5, 2), (2, 2, 1), (2, 5, 2)]
    for row, col, piece in moves:
        board5.drop_piece(row, col, piece)
    test_cases.append(("Tablero Complejo", board5))
    
    return test_cases

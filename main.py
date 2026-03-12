import sys
import os
from game_board import ConnectFourBoard, PLAYER_1, PLAYER_2
from minimax import get_best_move_minimax
from alpha_beta import get_best_move_alpha_beta
from performance import PerformanceComparison, create_test_boards

# Crear carpeta assets si no existe
ASSETS_DIR = 'assets'
if not os.path.exists(ASSETS_DIR):
    os.makedirs(ASSETS_DIR)


def play_interactive_game():
    print("\n" + "="*60)
    print("  CONNECT FOUR - Juego Interactivo")
    print("="*60)
    print("\nJugarás como Jugador 1 (X) contra la IA (O)")
    print("La IA usa el algoritmo Alpha-Beta\n")
    
    board = ConnectFourBoard()
    game_over = False
    turn = 0  # 0 = Jugador 1, 1 = IA
    
    # Seleccionar profundidad
    try:
        depth_input = input("Selecciona la profundidad de búsqueda para la IA (3-6, default=4): ").strip()
        depth = int(depth_input) if depth_input else 4
        depth = max(3, min(6, depth))
    except:
        depth = 4
    
    print(f"\nProfundidad seleccionada: {depth}\n")
    
    while not game_over:
        print(board)
        print()
        
        if turn == 0:
            # Turno del jugador
            valid_locations = board.get_valid_locations()
            print(f"Columnas válidas: {valid_locations}")
            
            try:
                col = int(input("Tu turno - Selecciona una columna (0-6): "))
                if col not in valid_locations:
                    print("Columna inválida. Intenta de nuevo.")
                    continue
            except:
                print("Entrada inválida. Intenta de nuevo.")
                continue
            
            row = board.get_next_open_row(col)
            board.drop_piece(row, col, PLAYER_1)
            
            if board.is_winning_move(PLAYER_1):
                print(board)
                print("\n¡Felicidades! ¡Has ganado!")
                game_over = True
        
        else:
            # Turno de la IA
            print("Turno de la IA...")
            col, value, stats = get_best_move_alpha_beta(board, depth)
            
            if col is not None:
                row = board.get_next_open_row(col)
                board.drop_piece(row, col, PLAYER_2)
                print(f"La IA eligió la columna {col}")
                print(f"Nodos explorados: {stats.nodes_explored}")
                
                if board.is_winning_move(PLAYER_2):
                    print(board)
                    print("\nLa IA ha ganado. ¡Mejor suerte la próxima vez!")
                    game_over = True
        
        # Verificar empate
        if len(board.get_valid_locations()) == 0 and not game_over:
            print(board)
            print("\n¡Empate! El tablero está lleno.")
            game_over = True
        
        turn = 1 - turn  # Alternar turnos


def run_performance_tests():
    print("\n" + "="*80)
    print("  LABORATORIO 6 - TASK 2: COMPARACIÓN MINIMAX VS ALPHA-BETA")
    print("="*80)
    
    # Crear comparador
    comparator = PerformanceComparison()
    
    # Obtener tableros de prueba
    test_boards = create_test_boards()
    
    # Profundidades a probar
    depths = [3, 4, 5]
    
    # Ejecutar tests para cada tablero
    for name, board in test_boards:
        for depth in depths:
            test_name = f"{name} - Profundidad {depth}"
            comparator.compare_algorithms(board, depth, test_name)
    
    # Imprimir resumen
    comparator.print_summary()
    
    return comparator


def show_example_comparison():
    print("\n" + "="*80)
    print("  EJEMPLO DE COMPARACIÓN")
    print("="*80)
    
    # Crear un tablero de ejemplo
    board = ConnectFourBoard()
    board.drop_piece(0, 3, 1)
    board.drop_piece(1, 3, 2)
    board.drop_piece(0, 2, 1)
    board.drop_piece(0, 4, 2)
    
    comparator = PerformanceComparison()
    comparator.compare_algorithms(board, depth=4, test_name="Ejemplo de Comparación")


def main():
    print("\n" + "="*80)
    print("  CONNECT FOUR - MINIMAX vs ALPHA-BETA")
    print("  Laboratorio 6 - Inteligencia Artificial")
    print("="*80)
    print("\nOpciones:")
    print("1. Ejecutar todos los tests de rendimiento (Task 2.1, 2.2, 2.3)")
    print("2. Ver ejemplo de comparación")
    print("3. Jugar contra la IA")
    print("4. Salir")
    
    try:
        choice = input("\nSelecciona una opción (1-4): ").strip()
        
        if choice == '1':
            run_performance_tests()
        elif choice == '2':
            show_example_comparison()
        elif choice == '3':
            play_interactive_game()
        elif choice == '4':
            print("\n¡Hasta luego!")
            return
        else:
            print("\nOpción inválida. Ejecutando tests de rendimiento por defecto...\n")
            run_performance_tests()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

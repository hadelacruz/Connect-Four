import sys
import os
import random
from game_board import ConnectFourBoard, PLAYER_1, PLAYER_2
from alpha_beta import get_best_move_alpha_beta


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


def play_ai_vs_random():
    """La IA juega contra un agente aleatorio para demostrar que sabe ganar."""
    print("\n" + "="*60)
    print("  IA vs AGENTE ALEATORIO")
    print("="*60)
    print("\nLa IA (Alpha-Beta) jugará contra un agente aleatorio")
    print("para demostrar que puede ganar consistentemente.\n")
    
    # Seleccionar número de juegos
    try:
        num_games_input = input("¿Cuántos juegos deseas simular? (default=5): ").strip()
        num_games = int(num_games_input) if num_games_input else 5
        num_games = max(1, min(20, num_games))  # Entre 1 y 20
    except:
        num_games = 5
    
    # Seleccionar profundidad
    try:
        depth_input = input("Selecciona la profundidad de búsqueda para la IA (3-5, default=4): ").strip()
        depth = int(depth_input) if depth_input else 4
        depth = max(3, min(5, depth))
    except:
        depth = 4
    
    print(f"\nSimulando {num_games} juego(s) con profundidad {depth}...\n")
    
    # Estadísticas
    ia_wins = 0
    random_wins = 0
    draws = 0
    
    for game_num in range(1, num_games + 1):
        print(f"{'='*60}")
        print(f"Juego {game_num}/{num_games}")
        print(f"{'='*60}")
        
        board = ConnectFourBoard()
        game_over = False
        turn = 0  # 0 = IA, 1 = Aleatorio
        move_count = 0
        
        while not game_over:
            move_count += 1
            valid_locations = board.get_valid_locations()
            
            if len(valid_locations) == 0:
                draws += 1
                print("\n¡Empate! El tablero está lleno.\n")
                break
            
            if turn == 0:
                # Turno de la IA
                col, value, stats = get_best_move_alpha_beta(board, depth)
                if col is None:
                    col = random.choice(valid_locations)
                
                row = board.get_next_open_row(col)
                board.drop_piece(row, col, PLAYER_1)
                print(f"Movimiento {move_count}: IA eligió columna {col}")
                
                if board.is_winning_move(PLAYER_1):
                    print("\n" + str(board))
                    print("\n¡La IA (Alpha-Beta) HA GANADO!\n")
                    ia_wins += 1
                    game_over = True
            else:
                # Turno del agente aleatorio
                col = random.choice(valid_locations)
                row = board.get_next_open_row(col)
                board.drop_piece(row, col, PLAYER_2)
                print(f"Movimiento {move_count}: Agente aleatorio eligió columna {col}")
                
                if board.is_winning_move(PLAYER_2):
                    print("\n" + str(board))
                    print("\n¡El agente aleatorio ha ganado!\n")
                    random_wins += 1
                    game_over = True
            
            turn = 1 - turn  # Alternar turnos
        
        # Mostrar tablero final si no es victoria
        if not game_over or len(valid_locations) == 0:
            print("\n" + str(board) + "\n")
    
    # Resumen final
    print("\n" + "="*60)
    print("  RESUMEN DE RESULTADOS")
    print("="*60)
    print(f"Total de juegos: {num_games}")
    print(f"Victorias de la IA (Alpha-Beta): {ia_wins} ({ia_wins/num_games*100:.1f}%)")
    print(f"Victorias del agente aleatorio: {random_wins} ({random_wins/num_games*100:.1f}%)")
    print(f"Empates: {draws} ({draws/num_games*100:.1f}%)")
    print("\n" + "="*60)
    
    if ia_wins > random_wins:
        print("✓ La IA demostró ser superior al agente aleatorio")
    elif ia_wins == num_games:
        print("✓ ¡La IA ganó TODOS los juegos! Dominio completo.")
    print("="*60 + "\n")


def main():
    print("\n" + "="*80)
    print("  CONNECT FOUR - IA con Alpha-Beta Pruning")
    print("  Laboratorio 6 - Inteligencia Artificial")
    print("="*80)
    print("\nOpciones:")
    print("1. IA vs Agente Aleatorio (demostrar que la IA sabe ganar)")
    print("2. Jugar contra la IA (intenta ganarle)")
    print("3. Salir")
    print("\nNota: Para ver análisis completo Task 2.1-2.3, ejecuta: jupyter notebook resultados.ipynb")
    
    try:
        choice = input("\nSelecciona una opción (1-3): ").strip()
        
        if choice == '1':
            play_ai_vs_random()
        elif choice == '2':
            play_interactive_game()
        elif choice == '3':
            print("\n¡Hasta luego!")
            return
        else:
            print("\nOpción inválida. Selecciona 1, 2 o 3.")
            return
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

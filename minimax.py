
import math
from typing import Tuple, Optional
from game_board import ConnectFourBoard, PLAYER_1, PLAYER_2
from evaluation import score_position


class MinimaxStats:
    
    def __init__(self):
        self.nodes_explored = 0
        self.max_depth_reached = 0
        self.terminal_nodes = 0
        self.pruned_branches = 0  # No usado en Minimax puro, pero mantenido para consistencia
    
    def reset(self):
        self.nodes_explored = 0
        self.max_depth_reached = 0
        self.terminal_nodes = 0
        self.pruned_branches = 0
    
    def __str__(self):
        return (f"Nodos explorados: {self.nodes_explored}\n"
                f"Profundidad máxima alcanzada: {self.max_depth_reached}\n"
                f"Nodos terminales: {self.terminal_nodes}")


def minimax(
    board: ConnectFourBoard,
    depth: int,
    maximizing_player: bool,
    stats: Optional[MinimaxStats] = None
) -> Tuple[Optional[int], int]:

    # Actualizar estadísticas
    if stats:
        stats.nodes_explored += 1
        current_depth = stats.max_depth_reached
        stats.max_depth_reached = max(stats.max_depth_reached, depth)
    
    valid_locations = board.get_valid_locations()
    is_terminal = board.is_terminal_node()
    
    # Casos base
    if depth == 0 or is_terminal:
        if stats and is_terminal:
            stats.terminal_nodes += 1
        
        if is_terminal:
            if board.is_winning_move(PLAYER_2):
                return (None, 100000000000000)
            elif board.is_winning_move(PLAYER_1):
                return (None, -100000000000000)
            else:  # No hay más movimientos válidos (empate)
                return (None, 0)
        else:  # Profundidad = 0
            return (None, score_position(board, PLAYER_2))
    
    # Jugador MAX (IA)
    if maximizing_player:
        value = -math.inf
        best_col = valid_locations[0]  # Por defecto, primera columna válida
        
        for col in valid_locations:
            row = board.get_next_open_row(col)
            temp_board = board.copy()
            temp_board.drop_piece(row, col, PLAYER_2)
            
            new_score = minimax(temp_board, depth - 1, False, stats)[1]
            
            if new_score > value:
                value = new_score
                best_col = col
        
        return best_col, value
    
    # Jugador MIN (Humano)
    else:
        value = math.inf
        best_col = valid_locations[0]
        
        for col in valid_locations:
            row = board.get_next_open_row(col)
            temp_board = board.copy()
            temp_board.drop_piece(row, col, PLAYER_1)
            
            new_score = minimax(temp_board, depth - 1, True, stats)[1]
            
            if new_score < value:
                value = new_score
                best_col = col
        
        return best_col, value


def get_best_move_minimax(
    board: ConnectFourBoard,
    depth: int = 4,
    stats: Optional[MinimaxStats] = None
) -> Tuple[int, int, MinimaxStats]:

    if stats is None:
        stats = MinimaxStats()
    else:
        stats.reset()
    
    col, value = minimax(board, depth, True, stats)
    
    return col, value, stats

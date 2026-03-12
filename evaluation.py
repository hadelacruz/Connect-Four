
from game_board import ConnectFourBoard, PLAYER_1, PLAYER_2, EMPTY, ROWS, COLS, WINDOW_LENGTH


def evaluate_window(window, piece):
    score = 0
    opp_piece = PLAYER_1 if piece == PLAYER_2 else PLAYER_2
    
    # Contar piezas en la ventana
    piece_count = window.count(piece)
    empty_count = window.count(EMPTY)
    opp_count = window.count(opp_piece)
    
    # Puntuación según el número de piezas
    if piece_count == 4:
        score += 100  # Cuatro en línea
    elif piece_count == 3 and empty_count == 1:
        score += 5    # Tres en línea con espacio
    elif piece_count == 2 and empty_count == 2:
        score += 2    # Dos en línea con espacios
    
    # Penalizar oportunidades del oponente
    if opp_count == 3 and empty_count == 1:
        score -= 4    # Oponente tiene 3 en línea
    
    return score


def score_position(board: ConnectFourBoard, piece: int) -> int:
    score = 0
    
    # Bonificación por piezas en el centro
    center_array = [int(i) for i in list(board.board[:, COLS//2])]
    center_count = center_array.count(piece)
    score += center_count * 3
    
    # Evaluar posiciones horizontales
    for r in range(ROWS):
        row_array = [int(i) for i in list(board.board[r, :])]
        for c in range(COLS - 3):
            window = row_array[c:c + WINDOW_LENGTH]
            score += evaluate_window(window, piece)
    
    # Evaluar posiciones verticales
    for c in range(COLS):
        col_array = [int(i) for i in list(board.board[:, c])]
        for r in range(ROWS - 3):
            window = col_array[r:r + WINDOW_LENGTH]
            score += evaluate_window(window, piece)
    
    # Evaluar diagonales positivas
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board.board[r+i][c+i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)
    
    # Evaluar diagonales negativas
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board.board[r+3-i][c+i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)
    
    return score

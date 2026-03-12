
import numpy as np
from typing import List, Tuple, Optional

# Constantes
ROWS = 6
COLS = 7
EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2
WINDOW_LENGTH = 4


class ConnectFourBoard:    
    def __init__(self):
        self.board = np.zeros((ROWS, COLS), dtype=int)
        self.rows = ROWS
        self.cols = COLS
    
    def copy(self):
        new_board = ConnectFourBoard()
        new_board.board = self.board.copy()
        return new_board
    
    def is_valid_location(self, col: int) -> bool:
        return self.board[ROWS - 1][col] == EMPTY
    
    def get_next_open_row(self, col: int) -> Optional[int]:
        for r in range(ROWS):
            if self.board[r][col] == EMPTY:
                return r
        return None
    
    def drop_piece(self, row: int, col: int, piece: int):

        self.board[row][col] = piece
    
    def get_valid_locations(self) -> List[int]:
        return [col for col in range(COLS) if self.is_valid_location(col)]
    
    def is_winning_move(self, piece: int) -> bool:
        # Verificar horizontal
        for c in range(COLS - 3):
            for r in range(ROWS):
                if (self.board[r][c] == piece and 
                    self.board[r][c+1] == piece and
                    self.board[r][c+2] == piece and 
                    self.board[r][c+3] == piece):
                    return True
        
        # Verificar vertical
        for c in range(COLS):
            for r in range(ROWS - 3):
                if (self.board[r][c] == piece and 
                    self.board[r+1][c] == piece and
                    self.board[r+2][c] == piece and 
                    self.board[r+3][c] == piece):
                    return True
        
        # Verificar diagonal positiva
        for c in range(COLS - 3):
            for r in range(ROWS - 3):
                if (self.board[r][c] == piece and 
                    self.board[r+1][c+1] == piece and
                    self.board[r+2][c+2] == piece and 
                    self.board[r+3][c+3] == piece):
                    return True
        
        # Verificar diagonal negativa
        for c in range(COLS - 3):
            for r in range(3, ROWS):
                if (self.board[r][c] == piece and 
                    self.board[r-1][c+1] == piece and
                    self.board[r-2][c+2] == piece and 
                    self.board[r-3][c+3] == piece):
                    return True
        
        return False
    
    def is_terminal_node(self) -> bool:
        return (self.is_winning_move(PLAYER_1) or 
                self.is_winning_move(PLAYER_2) or 
                len(self.get_valid_locations()) == 0)
    
    def print_board(self):
        print(np.flip(self.board, 0))
        print()
    
    def __str__(self) -> str:
        symbols = {EMPTY: '·', PLAYER_1: 'X', PLAYER_2: 'O'}
        result = []
        for r in range(ROWS - 1, -1, -1):
            row = ' '.join(symbols[self.board[r][c]] for c in range(COLS))
            result.append(row)
        result.append('-' * (COLS * 2 - 1))
        result.append(' '.join(str(i) for i in range(COLS)))
        return '\n'.join(result)

import random
import os

SIZE = 4

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def init_board():
    board = [[0] * SIZE for _ in range(SIZE)]
    add_tile(board)
    add_tile(board)
    return board

def add_tile(board):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 2 if random.random() < 0.9 else 4

def print_board(board):
    clear()
    print("2048 Game (Use W/A/S/D to move, Q to quit)\n")
    for row in board:
        print("+----" * SIZE + "+")
        print("".join(f"|{num or '':^4}" for num in row) + "|")
    print("+----" * SIZE + "+")

def compress(row):
    new = [num for num in row if num != 0]
    new += [0] * (SIZE - len(new))
    return new

def merge(row):
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
    return row

def move_left(board):
    new_board = []
    for row in board:
        row = compress(row)
        row = merge(row)
        row = compress(row)
        new_board.append(row)
    return new_board

def move_right(board):
    return [list(reversed(r)) for r in move_left([list(reversed(r)) for r in board])]

def transpose(board):
    return [list(row) for row in zip(*board)]

def move_up(board):
    return transpose(move_left(transpose(board)))

def move_down(board):
    return transpose(move_right(transpose(board)))

def can_move(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return True
            if c + 1 < SIZE and board[r][c] == board[r][c + 1]:
                return True
            if r + 1 < SIZE and board[r][c] == board[r + 1][c]:
                return True
    return False

def main():
    board = init_board()
    while True:
        print_board(board)
        if not can_move(board):
            print("\nGame Over!")
            break
        move = input("\nMove: ").lower()
        if move == 'q':
            break
        new_board = [row[:] for row in board]
        if move == 'w':
            board = move_up(board)
        elif move == 's':
            board = move_down(board)
        elif move == 'a':
            board = move_left(board)
        elif move == 'd':
            board = move_right(board)
        if board != new_board:
            add_tile(board)

if __name__ == "__main__":
    main()

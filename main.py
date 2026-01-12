import curses
import time
import random

width, height = 10, 20

SHAPES = {
    "I": [
        ["....",
         "####",
         "....",
         "...."],
        ["..#.",
         "..#.",
         "..#.",
         "..#."],
        ["....",
         "....",
         "####",
         "...."],
        [".#..",
         ".#..",
         ".#..",
         ".#.."],
    ],
    "O": [
        ["....",
         ".##.",
         ".##.",
         "...."],
        ["....",
         ".##.",
         ".##.",
         "...."],
        ["....",
         ".##.",
         ".##.",
         "...."],
        ["....",
         ".##.",
         ".##.",
         "...."],
    ],
    "T": [
        ["....",
         ".###",
         "..#.",
         "...."],
        ["..#.",
         ".##.",
         "..#.",
         "...."],
        ["..#.",
         ".###",
         "....",
         "...."],
        ["..#.",
         "..##",
         "..#.",
         "...."],
    ],
    "S": [
        ["....",
         "..##",
         ".##.",
         "...."],
        ["..#.",
         "..##",
         "...#",
         "...."],
        ["....",
         "..##",
         ".##.",
         "...."],
        ["..#.",
         "..##",
         "...#",
         "...."],
    ],
    "Z": [
        ["....",
         ".##.",
         "..##",
         "...."],
        ["...#",
         "..##",
         "..#.",
         "...."],
        ["....",
         ".##.",
         "..##",
         "...."],
        ["...#",
         "..##",
         "..#.",
         "...."],
    ],
    "J": [
        ["....",
         ".###",
         "...#",
         "...."],
        ["..##",
         "..#.",
         "..#.",
         "...."],
        ["....",
         ".#..",
         ".###",
         "...."],
        ["..#.",
         "..#.",
         ".##.",
         "...."],
    ],
    "L": [
        ["....",
         ".###",
         ".#..",
         "...."],
        ["..#.",
         "..#.",
         "..##",
         "...."],
        ["....",
         "...#",
         ".###",
         "...."],
        [".##.",
         "..#.",
         "..#.",
         "...."],
    ],
}

def new_piece():
    kind = random.choice(list(SHAPES.keys()))
    return {'kind': kind, 'rotation': 0, 'x': width // 2 - 2, 'y':0}

def cells(piece):
    shape = SHAPES[piece['kind']][piece['rotation']]
    for r in range(4):
        for c in range(4):
            if shape[r][c] == '#':
                yield piece['x'] + c, piece['y'] + r

def collides(board, piece, dx=0, dy=0, drot=0):
    test = dict(piece)
    test['x'] += dx
    test['y'] += dy
    test['rotation'] = (test['rotation'] + drot) % 4
    for x, y in cells(test):
        if x < 0 or x >= width or y < 0 or y >= height:
            return True
        if board[y][x] != 0:
            return True
    return False

def lock_piece(board, piece):
    for x, y in cells(piece):
        if 0 <= y < height:
            board[y][x] = 1

def clear_lines(board):
    new_board = [row for row in board if any(v == 0 for v in row)]
    cleared = height - len(new_board)
    while len(new_board) < height:
        new_board.insert(0, [0] * width)
    return new_board, cleared

def draw(stdscr: curses.window, board, piece, score):
    stdscr.erase()
    stdscr.addstr(0, 0, f'TETRIS  Score: {score}')

    top = 2
    left = 2
    stdscr.addstr(top - 1, left, '+' + '-' * (width * 2) + '+')
    for y in range(height):
        stdscr.addstr(top + y, left, '|')
        for x in range(width):
            ch = '  ' if board[y][x] == 0 else '[]'
            stdscr.addstr(top + y, left + 1 + x * 2, ch)
        stdscr.addstr(top + y, left + 1 + width * 2, '|')
        stdscr.addstr(top + height, left, '+' + '-' * (width * 2) + '+')
    
    for x, y in cells(piece):
        if 0 <= y < height:
            stdscr.addstr(top + y, left + 1 + x * 2, '[]')

    stdscr.addstr(top, left + 1 + width * 2 + 3, 'Controls:')
    stdscr.addstr(top + 1, left + 1 + width * 2 + 3, '← →  move')
    stdscr.addstr(top + 2, left + 1 + width * 2 + 3, '↑    rotate')
    stdscr.addstr(top + 3, left + 1 + width * 2 + 3, '↓    soft drop')
    stdscr.addstr(top + 4, left + 1 + width * 2 + 3, 'space hard drop')
    stdscr.addstr(top + 5, left + 1 + width * 2 + 3, 'q    quit')
    stdscr.refresh()

def game(stdscr: curses.window):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    board = [[0] * width for _ in range(height)]
    piece = new_piece()
    score = 0

    fall_delay = 0.5
    last_fall = time.time()

    while True:
        now = time.time()

        # input
        k = stdscr.getch()
        if k == ord('q'):
            break
        elif k == curses.KEY_LEFT:
            if not collides(board, piece, dx=-1):
                piece['x'] -= 1
        elif k == curses.KEY_RIGHT:
            if not collides(board, piece, dx=1):
                piece['x'] += 1
        elif k == curses.KEY_DOWN:
            if not collides(board, piece, dy=1):
                piece['y'] += 1
        elif k == curses.KEY_UP:
            if not collides(board, piece, drot=1):
                piece['rotation'] = (piece['rotation'] + 1) % 4
        elif k == ord(' '):
            while not collides(board, piece, dy=1):
                piece['y'] += 1

        # gravity
        if now - last_fall >= fall_delay:
            last_fall = now
            if not collides(board, piece, dy=1):
                piece['y'] += 1
            else:
                lock_piece(board, piece)
                board, cleared = clear_lines(board)
                score += cleared * 100
                piece = new_piece()
                if collides(board, piece):
                    draw(stdscr, board, piece, score)
                    stdscr.nodelay(False)
                    stdscr.addstr(1, 0, 'GAME OVER. Press any key.')
                    stdscr.getch()
                    break

        draw(stdscr, board, piece, score)
        time.sleep(0.02)

def main():
    curses.wrapper(game)

if __name__ == '__main__':
    main()
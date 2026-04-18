import pygame, sys

pygame.init()

# Constants
WIDTH, HEIGHT = 900, 900
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe!")

# Colors
BG_COLOR = (214, 201, 227)
LINE_COLOR = (255, 255, 255) # Color of the winning line
TEXT_COLOR = (50, 50, 50)

# Assets
BOARD_IMG = pygame.image.load("assets/Board.png")
X_IMG = pygame.image.load("assets/X.png")
O_IMG = pygame.image.load("assets/O.png")

# Scaling
BOARD_IMG = pygame.transform.scale(BOARD_IMG, (600, 600))
X_IMG = pygame.transform.scale(X_IMG, (160, 160))
O_IMG = pygame.transform.scale(O_IMG, (160, 160))

# Fonts
FONT = pygame.font.SysFont("Arial", 60, bold=True)

# Positioning Math
BOARD_X, BOARD_Y = 150, 150
CELL_SIZE = 200

# Game State
board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
graphical_board = [[[None, None], [None, None], [None, None]], 
                    [[None, None], [None, None], [None, None]], 
                    [[None, None], [None, None], [None, None]]]

to_move = 'X'
game_finished = False
winner_msg = ""
win_line_coords = None # Stores ((start_x, start_y), (end_x, end_y))

def render_board(board, ximg, oimg):
    global graphical_board
    for i in range(3):
        for j in range(3):
            center_x = BOARD_X + (j * CELL_SIZE) + (CELL_SIZE // 2)
            center_y = BOARD_Y + (i * CELL_SIZE) + (CELL_SIZE // 2)
            
            if board[i][j] == 'X':
                graphical_board[i][j][0] = ximg
                graphical_board[i][j][1] = ximg.get_rect(center=(center_x, center_y))
            elif board[i][j] == 'O':
                graphical_board[i][j][0] = oimg
                graphical_board[i][j][1] = oimg.get_rect(center=(center_x, center_y))

def check_win(board):
    global win_line_coords
    
    # Check Rows
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2]:
            y = BOARD_Y + (i * CELL_SIZE) + (CELL_SIZE // 2)
            win_line_coords = ((BOARD_X, y), (BOARD_X + 600, y))
            return board[i][0]

    # Check Columns
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i]:
            x = BOARD_X + (i * CELL_SIZE) + (CELL_SIZE // 2)
            win_line_coords = ((x, BOARD_Y), (x, BOARD_Y + 600))
            return board[0][i]

    # Check Diagonals
    if board[0][0] == board[1][1] == board[2][2]:
        win_line_coords = ((BOARD_X, BOARD_Y), (BOARD_X + 600, BOARD_Y + 600))
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0]:
        win_line_coords = ((BOARD_X + 600, BOARD_Y), (BOARD_X, BOARD_Y + 600))
        return board[0][2]

    # Check Draw
    flat_board = [item for sublist in board for item in sublist]
    if all(isinstance(x, str) for x in flat_board):
        return "DRAW"
        
    return None

def reset_game():
    global board, graphical_board, to_move, game_finished, winner_msg, win_line_coords
    board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    graphical_board = [[[None, None], [None, None], [None, None]], 
                        [[None, None], [None, None], [None, None]], 
                        [[None, None], [None, None], [None, None]]]
    to_move = 'X'
    game_finished = False
    winner_msg = ""
    win_line_coords = None

# Main Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_finished:
                reset_game()
            else:
                current_pos = pygame.mouse.get_pos()
                col = (current_pos[0] - BOARD_X) // CELL_SIZE
                row = (current_pos[1] - BOARD_Y) // CELL_SIZE
                
                if 0 <= row < 3 and 0 <= col < 3 and board[row][col] not in ['X', 'O']:
                    board[row][col] = to_move
                    render_board(board, X_IMG, O_IMG)
                    
                    res = check_win(board)
                    if res:
                        game_finished = True
                        winner_msg = "It's a Draw!" if res == "DRAW" else f"Congrats! {res} Wins!"
                    else:
                        to_move = 'O' if to_move == 'X' else 'X'

    # Drawing
    SCREEN.fill(BG_COLOR)
    SCREEN.blit(BOARD_IMG, (BOARD_X, BOARD_Y))
    
    # Draw X and O
    for i in range(3):
        for j in range(3):
            if graphical_board[i][j][0] is not None:
                SCREEN.blit(graphical_board[i][j][0], graphical_board[i][j][1])
    
    # Draw Winning Line
    if win_line_coords:
        pygame.draw.line(SCREEN, LINE_COLOR, win_line_coords[0], win_line_coords[1], 10)

    # Draw Message
    if winner_msg:
        text_surf = FONT.render(winner_msg, True, TEXT_COLOR)
        text_rect = text_surf.get_rect(center=(WIDTH // 2, BOARD_Y // 2))
        SCREEN.blit(text_surf, text_rect)

    pygame.display.update()
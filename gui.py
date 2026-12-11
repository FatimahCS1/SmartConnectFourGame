"""
Copyright (CC) 2026 Fatimah Abdullah Alhabshi, Sedra Amro Alyaseen, Majd Idris 
This software was developed as part of a project for CS1360 course at Imam 
Mohammad ibn Saud Islamic University. 
Permission is granted to use, copy, and modify this software for educational and non
commercial research purposes only, provided that proper attribution is given to the 
authors and the university. 
Commercial use, sublicensing, or redistribution for profit is prohibited without prior 
written approval from Imam Mohammad ibn Saud Islamic University. 
This program is distributed in the hope that it will be useful, but WITHOUT ANY 
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS 
FOR A PARTICULAR PURPOSE.   
The above copyright notice and this permission notice shall be included in all copies or 
substantial portions of the Software. 

"""

import sys
import pygame

from board import (
    ROWS, COLS, EMPTY, YELLOW, RED,
    create_board, get_valid_moves, make_move,
    check_winner, is_draw
)

from alpha_beta import get_best_move as alpha_beta_move
from mcts import get_best_move as mcts_move



pygame.init()
pygame.display.set_icon(
    pygame.Surface((32, 32), pygame.SRCALPHA)
)

WIDTH = 1000
HEIGHT = 850

MIN_WIDTH = 800
MIN_HEIGHT = 700

SCREEN = pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.RESIZABLE
)

pygame.display.set_caption("Connect Four Smart Game")

CLOCK = pygame.time.Clock()



BACKGROUND = (24, 27, 32)
MENU_BACKGROUND = (34, 38, 45)
BOARD_COLOR = (34, 82, 196)

BLACK = (246, 247, 250)
DARK_GRAY = (190, 196, 207)
LIGHT_GRAY = (45, 49, 58)
BORDER_COLOR = (65, 71, 82)
PANEL_COLOR = (27, 30, 36)

WHITE = (255, 255, 255)

YELLOW_COLOR = (255, 205, 35)
RED_COLOR = (220, 65, 70)

GREEN = (49, 126, 105)
GREEN_HOVER = (60, 148, 123)

BUTTON_COLOR = (39, 43, 51)
BUTTON_HOVER = (51, 57, 67)

WIN_OUTLINE = (91, 199, 151)



TITLE_FONT = pygame.font.SysFont(
    "arial",
    38,
    bold=True
)

HEADING_FONT = pygame.font.SysFont(
    "arial",
    22,
    bold=True
)

FONT = pygame.font.SysFont(
    "arial",
    19,
    bold=True
)

SMALL_FONT = pygame.font.SysFont(
    "arial",
    15,
    bold=True
)

BUTTON_FONT = pygame.font.SysFont(
    "arial",
    16,
    bold=True
)




board = create_board()

current_player = YELLOW

game_over = False
winner = None
winning_cells = []

game_mode = "human_vs_ai"
human_player = YELLOW

algorithms = {
    YELLOW: ["alpha_beta", 6],
    RED: ["mcts", 1000]
}

open_dropdown = None




def draw_text(
    text,
    font,
    color,
    x,
    y
):

    image = font.render(
        str(text),
        True,
        color
    )

    rect = image.get_rect(
        center=(int(x), int(y))
    )

    SCREEN.blit(image, rect)


def draw_button(
    text,
    rect,
    color=BUTTON_COLOR,
    font=BUTTON_FONT,
    text_color=BLACK,
    hover_color=BUTTON_HOVER
):

    mouse_pos = pygame.mouse.get_pos()

    current_color = color

    if rect.collidepoint(mouse_pos):
        current_color = hover_color

    pygame.draw.rect(
        SCREEN,
        current_color,
        rect,
        border_radius=8
    )

    pygame.draw.rect(
        SCREEN,
        BORDER_COLOR,
        rect,
        width=1,
        border_radius=8
    )

    draw_text(
        text,
        font,
        text_color,
        rect.centerx,
        rect.centery
    )

   


def draw_primary_button(text, rect):

    draw_button(
        text,
        rect,
        color=GREEN,
        font=BUTTON_FONT,
        text_color=WHITE,
        hover_color=GREEN_HOVER
    )


def piece_color(player):

    return (
        YELLOW_COLOR
        if player == YELLOW
        else RED_COLOR
    )




def get_board_layout():

    available_width = WIDTH - 64
    available_height = HEIGHT - 230

    cell_size = min(
        available_width / COLS,
        available_height / ROWS,
        105
    )

    cell_size = max(55, int(cell_size))

    board_width = cell_size * COLS
    board_height = cell_size * ROWS

    board_left = (WIDTH - board_width) // 2
    board_top = max(112, int(HEIGHT * 0.15))

    board_rect = pygame.Rect(
        board_left,
        board_top,
        board_width,
        board_height
    )

    radius = int(cell_size * 0.40)

    return (
        cell_size,
        radius,
        board_rect
    )




def find_winning_cells(player):

    """Return the four cells that form the winning line."""

    directions = (
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1)
    )

    for row in range(ROWS):

        for col in range(COLS):

            if board[row][col] != player:
                continue

            for row_step, col_step in directions:

                cells = [
                    (
                        row + step * row_step,
                        col + step * col_step
                    )
                    for step in range(4)
                ]

                if all(
                    0 <= r < ROWS
                    and 0 <= c < COLS
                    and board[r][c] == player
                    for r, c in cells
                ):

                    return cells

    return []




def draw_board(mouse_pos=None):

    SCREEN.fill(BACKGROUND)

    cell_size, radius, board_rect = get_board_layout()

   

    if game_over:

        if winner == YELLOW:

            message = "YELLOW WINS!"
            status_color = YELLOW_COLOR

        elif winner == RED:

            message = "RED WINS!"
            status_color = RED_COLOR

        else:

            message = "IT'S A DRAW!"
            status_color = BLACK

    else:

        player_name = (
            "YELLOW"
            if current_player == YELLOW
            else "RED"
        )

        message = f"{player_name}'S TURN"
        status_color = piece_color(current_player)

    draw_text(
        message,
        HEADING_FONT,
        status_color,
        WIDTH // 2,
        55
    )

   

    if (
        not game_over
        and not is_ai_turn()
        and mouse_pos is not None
    ):

        mouse_x, mouse_y = mouse_pos

        if board_rect.collidepoint(mouse_x, mouse_y):

            col = (
                mouse_x - board_rect.left
            ) // cell_size

            if col in get_valid_moves(board):

                preview_x = (
                    board_rect.left
                    + col * cell_size
                    + cell_size // 2
                )

                pygame.draw.circle(
                    SCREEN,
                    piece_color(current_player),
                    (
                        preview_x,
                        board_rect.top - 38
                    ),
                    radius
                )

    
    pygame.draw.rect(
        SCREEN,
        BOARD_COLOR,
        board_rect,
        border_radius=12
    )

   

    for row in range(ROWS):

        for col in range(COLS):

            center = (
                board_rect.left
                + col * cell_size
                + cell_size // 2,

                board_rect.top
                + row * cell_size
                + cell_size // 2
            )

            cell = board[row][col]

            if cell == YELLOW:

                color = YELLOW_COLOR

            elif cell == RED:

                color = RED_COLOR

            else:

                color = WHITE

            pygame.draw.circle(
                SCREEN,
                color,
                center,
                radius
            )

            if (row, col) in winning_cells:

                pygame.draw.circle(
                    SCREEN,
                    WIN_OUTLINE,
                    center,
                    radius + 5,
                    width=4
                )

   

    button_width = 210
    button_height = 46

    bottom_y = HEIGHT - 66

    back_rect = pygame.Rect(
        35,
        bottom_y,
        button_width,
        button_height
    )

    restart_rect = pygame.Rect(
        WIDTH - button_width - 35,
        bottom_y,
        button_width,
        button_height
    )

    draw_button(
        "BACK TO MENU",
        back_rect
    )

    draw_primary_button(
        "RESTART GAME",
        restart_rect
    )

   

    if not game_over and is_ai_turn():

        draw_text(
            "AI is thinking...",
            SMALL_FONT,
            DARK_GRAY,
            WIDTH // 2,
            HEIGHT - 105
        )

    pygame.display.flip()

    return back_rect, restart_rect, board_rect




def reset_game():

    global board
    global current_player
    global game_over
    global winner
    global winning_cells

    board = create_board()

    current_player = YELLOW

    game_over = False
    winner = None
    winning_cells = []


def switch_player():

    global current_player

    current_player = (
        RED
        if current_player == YELLOW
        else YELLOW
    )


def apply_move(column):

    global game_over
    global winner
    global winning_cells

    if column not in get_valid_moves(board):
        return

    make_move(
        board,
        column,
        current_player
    )

    
    if check_winner(board, current_player):

        winner = current_player
        game_over = True

        winning_cells = find_winning_cells(
            current_player
        )

    
    elif is_draw(board):

        winner = None
        game_over = True

    else:

        switch_player()




def get_ai_move(player):

    algorithm, parameter = algorithms[player]

    if algorithm == "alpha_beta":

        result = alpha_beta_move(
            board,
            parameter,
            player
        )

    else:

        result = mcts_move(
            board,
            parameter,
            player
        )

    
    if isinstance(result, tuple):

        return result[0]

    return result


def is_ai_turn():

    if game_mode == "human_vs_ai":

        return current_player != human_player

    if game_mode == "ai_vs_ai":

        return True

    return False




def draw_dropdown(
    label,
    rect,
    options,
    selected,
    dropdown_key
):

    draw_text(
        label,
        SMALL_FONT,
        DARK_GRAY,
        rect.centerx,
        rect.top - 20
    )

    mouse_pos = pygame.mouse.get_pos()

    color = (
        BUTTON_HOVER
        if rect.collidepoint(mouse_pos)
        else BUTTON_COLOR
    )

    pygame.draw.rect(
        SCREEN,
        color,
        rect,
        border_radius=8
    )

    pygame.draw.rect(
        SCREEN,
        BORDER_COLOR,
        rect,
        width=1,
        border_radius=8
    )

    draw_text(
        selected,
        SMALL_FONT,
        WHITE,
        rect.centerx - 10,
        rect.centery
    )

    arrow = "v" if open_dropdown != dropdown_key else "^"

    draw_text(
        arrow,
        SMALL_FONT,
        DARK_GRAY,
        rect.right - 22,
        rect.centery
    )

    menu_rects = []

    if open_dropdown == dropdown_key:

        option_height = 30

        menu_background = pygame.Rect(
            rect.left - 2,
            rect.bottom - 2,
            rect.width + 4,
            len(options) * option_height + 4
        )

        pygame.draw.rect(
            SCREEN,
            PANEL_COLOR,
            menu_background,
            border_radius=7
        )

        pygame.draw.rect(
            SCREEN,
            BORDER_COLOR,
            menu_background,
            width=1,
            border_radius=7
        )

        for index, option in enumerate(options):

            option_rect = pygame.Rect(
                rect.left,
                rect.bottom + index * option_height,
                rect.width,
                option_height
            )

            option_color = (
                (232, 236, 242)
                if option_rect.collidepoint(mouse_pos)
                else WHITE
            )

            pygame.draw.rect(
                SCREEN,
                option_color,
                option_rect
            )

            pygame.draw.rect(
                SCREEN,
                BORDER_COLOR,
                option_rect,
                width=1
            )

            draw_text(
                option,
                SMALL_FONT,
                (30, 33, 39),
                option_rect.centerx,
                option_rect.centery
            )

            menu_rects.append(
                (option_rect, option)
            )

    return menu_rects




def draw_menu():

    SCREEN.fill(MENU_BACKGROUND)

    draw_text(
        "CONNECT FOUR",
        TITLE_FONT,
        BLACK,
        WIDTH // 2,
        HEIGHT // 2 - 130
    )

    draw_text(
        "SMART GAME",
        SMALL_FONT,
        DARK_GRAY,
        WIDTH // 2,
        HEIGHT // 2 - 85
    )

    draw_text(
        "Choose a game mode",
        FONT,
        BLACK,
        WIDTH // 2,
        HEIGHT // 2 - 10
    )

    button_width = 280
    button_height = 55

    human_rect = pygame.Rect(
        (WIDTH - button_width) // 2,
        HEIGHT // 2 + 45,
        button_width,
        button_height
    )

    ai_rect = pygame.Rect(
        (WIDTH - button_width) // 2,
        HEIGHT // 2 + 120,
        button_width,
        button_height
    )

    draw_primary_button(
        "HUMAN VS AI",
        human_rect
    )

    draw_button(
        "AI VS AI",
        ai_rect
    )

    draw_text(
        "PREPARED BY",
        SMALL_FONT,
        DARK_GRAY,
        WIDTH // 2,
        HEIGHT - 160
    )
    
    draw_text(
        "Fatimah Alhabshi",
        FONT,
        BLACK,
        WIDTH // 2,
        HEIGHT - 130
    )
    
    draw_text(
        "Sedra Alyaseen",
        FONT,
        BLACK,
        WIDTH // 2,
        HEIGHT - 100
    )
    
    draw_text(
        "Majd Idris",
        FONT,
        BLACK,
        WIDTH // 2,
        HEIGHT - 70
    )

    pygame.display.flip()

    return {
        "human_vs_ai": human_rect,
        "ai_vs_ai": ai_rect
    }




def draw_settings():

    SCREEN.fill(BACKGROUND)

    draw_text(
        "GAME SETTINGS",
        TITLE_FONT,
        BLACK,
        WIDTH // 2,
        65
    )

    draw_text(
        "Configure your players",
        SMALL_FONT,
        DARK_GRAY,
        WIDTH // 2,
        105
    )

    controls = {}

   

    human_rect = pygame.Rect(
        WIDTH // 2 - 100,
        160,
        200,
        42
    )

    human_color_name = (
        "YELLOW"
        if human_player == YELLOW
        else "RED"
    )

    human_options = [
        "YELLOW",
        "RED"
    ]

    controls["human_color"] = {
        "rect": human_rect,
        "options": human_options,
        "selected": human_color_name
    }

    controls["human_color"]["menus"] = []

  

    card_width = min(350, (WIDTH - 100) // 2)
    card_height = 290

    gap = 30

    total_width = card_width * 2 + gap

    start_x = (WIDTH - total_width) // 2

    card_y = 265

    players = [
        (YELLOW, "YELLOW AI", YELLOW_COLOR, "yellow"),
        (RED, "RED AI", RED_COLOR, "red")
    ]

    for index, (player, title, title_color, key) in enumerate(players):

        card_x = start_x + index * (card_width + gap)

        card_rect = pygame.Rect(
            card_x,
            card_y,
            card_width,
            card_height
        )

        pygame.draw.rect(
            SCREEN,
            PANEL_COLOR,
            card_rect,
            border_radius=14
        )

        pygame.draw.rect(
            SCREEN,
            BORDER_COLOR,
            card_rect,
            width=1,
            border_radius=14
        )

        draw_text(
            title,
            HEADING_FONT,
            title_color,
            card_x + card_width // 2,
            card_y + 38
        )

        algorithm, parameter = algorithms[player]

        algorithm_rect = pygame.Rect(
            card_x + 30,
            card_y + 85,
            card_width - 60,
            42
        )

        algorithm_options = [
            "Alpha-Beta",
            "MCTS"
        ]

        algorithm_name = (
            "Alpha-Beta"
            if algorithm == "alpha_beta"
            else "MCTS"
        )

        controls[f"{key}_algorithm"] = {
            "rect": algorithm_rect,
            "options": algorithm_options,
            "selected": algorithm_name
        }

        controls[f"{key}_algorithm"]["menus"] = draw_dropdown(
            "Type",
            algorithm_rect,
            algorithm_options,
            algorithm_name,
            f"{key}_algorithm"
        )

        parameter_rect = pygame.Rect(
            card_x + 30,
            card_y + 215,
            card_width - 60,
            42
        )

        if algorithm == "alpha_beta":

            parameter_options = [
                "2",
                "6",
                "10"
            ]

            parameter_label = f"Depth: {parameter}"

        else:

            parameter_options = [
                "100",
                "1000",
                "2000"
            ]

            parameter_label = f"Simulations: {parameter}"

        controls[f"{key}_parameter"] = {
            "rect": parameter_rect,
            "options": parameter_options,
            "selected": str(parameter)
        }

        controls[f"{key}_parameter"]["menus"] = draw_dropdown(
            "Depth / simulations",
            parameter_rect,
            parameter_options,
            str(parameter),
            f"{key}_parameter"
        )

    controls["human_color"]["menus"] = draw_dropdown(
        "Human player color",
        human_rect,
        human_options,
        human_color_name,
        "human_color"
    )

 

    start_rect = pygame.Rect(
        WIDTH // 2 - 115,
        HEIGHT - 85,
        230,
        48
    )

    back_rect = pygame.Rect(
        30,
        30,
        120,
        40
    )

    draw_primary_button(
        "START GAME",
        start_rect
    )

    draw_button(
        "BACK",
        back_rect
    )

    controls["start"] = start_rect
    controls["back"] = back_rect

    pygame.display.flip()

    return controls




def handle_dropdown_click(key, option):

    global human_player

    if key == "human_color":

        human_player = (
            YELLOW
            if option == "YELLOW"
            else RED
        )

        return

    if key.endswith("_algorithm"):

        player = (
            YELLOW
            if key.startswith("yellow")
            else RED
        )

        if option == "Alpha-Beta":

            algorithms[player] = [
                "alpha_beta",
                6
            ]

        else:

            algorithms[player] = [
                "mcts",
                1000
            ]

        return

    if key.endswith("_parameter"):

        player = (
            YELLOW
            if key.startswith("yellow")
            else RED
        )

        algorithms[player][1] = int(option)


def process_settings_click(pos, controls):

    global open_dropdown

    if open_dropdown is not None:

        if open_dropdown in controls:

            for option_rect, option in controls[open_dropdown]["menus"]:

                if option_rect.collidepoint(pos):

                    handle_dropdown_click(
                        open_dropdown,
                        option
                    )

                    open_dropdown = None

                    return

    
    for key in [
        "human_color",
        "yellow_algorithm",
        "yellow_parameter",
        "red_algorithm",
        "red_parameter"
    ]:

        if controls[key]["rect"].collidepoint(pos):

            if open_dropdown == key:

                open_dropdown = None

            else:

                open_dropdown = key

            return

   
    if controls["back"].collidepoint(pos):

        open_dropdown = None
        return "back"

    if controls["start"].collidepoint(pos):

        open_dropdown = None
        return "start"

    open_dropdown = None

    return None




def main():

    global game_mode
    global human_player
    global game_over
    global winner
    global SCREEN
    global WIDTH
    global HEIGHT
    global open_dropdown

    state = "menu"

    running = True

    while running:

        CLOCK.tick(60)

        mouse_pos = pygame.mouse.get_pos()

        if state == "menu":

            menu_buttons = draw_menu()

        elif state == "settings":

            settings_buttons = draw_settings()

        elif state == "game":

            back_rect, restart_rect, board_rect = draw_board(
                mouse_pos
            )

            if not game_over and is_ai_turn():

                pygame.event.pump()

                column = get_ai_move(current_player)

                if column is None:

                    game_over = True
                    winner = None

                else:

                    apply_move(column)

        for event in pygame.event.get():

           

            if event.type == pygame.QUIT:

                running = False

            elif event.type == pygame.VIDEORESIZE:

                WIDTH = max(
                    MIN_WIDTH,
                    event.w
                )

                HEIGHT = max(
                    MIN_HEIGHT,
                    event.h
                )

                SCREEN = pygame.display.set_mode(
                    (WIDTH, HEIGHT),
                    pygame.RESIZABLE
                )

            

            elif (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
            ):

                if state == "menu":

                    if menu_buttons["human_vs_ai"].collidepoint(event.pos):

                        game_mode = "human_vs_ai"
                        state = "settings"

                    elif menu_buttons["ai_vs_ai"].collidepoint(event.pos):

                        game_mode = "ai_vs_ai"
                        state = "settings"

                elif state == "settings":

                    action = process_settings_click(
                        event.pos,
                        settings_buttons
                    )

                    if action == "back":

                        state = "menu"

                    elif action == "start":

                        reset_game()
                        state = "game"

                elif state == "game":

                    if back_rect.collidepoint(event.pos):

                        state = "menu"

                    elif restart_rect.collidepoint(event.pos):

                        reset_game()

                    elif (
                        not game_over
                        and not is_ai_turn()
                        and board_rect.collidepoint(event.pos)
                    ):

                        cell_size, _, _ = get_board_layout()

                        column = (
                            event.pos[0] - board_rect.left
                        ) // cell_size

                        apply_move(column)

    pygame.quit()

    sys.exit()


if __name__ == "__main__":
    main()

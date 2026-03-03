import sys;
import numpy as np;

num_files_lines = 15
board_rows = 11
board_columns = 11

empty = "."
jet_pack = "#"
transporter = "*"

white_serpent = "S"
black_serpent = "s"

white_old_woman = "O"
black_old_woman = "o"

white_grand_empress = "E"
black_grand_empress = "e"

white_prince_joey = "J"
black_prince_joey = "j"

white_catapult = "C"
black_catapult = "c"

white_gorilla = "G"
black_gorilla = "g"

white_golf_cart = "X"
black_golf_cart = "x"

white_time_machine = "H"
black_time_machine = "h"

white_beekeeper = "Z"
black_beekeeper = "z"

white_king = "K"
black_king = "k"

white_king_with_jet = "W"
black_king_with_jet = "w"

white_pawn = "P"
black_pawn = "p"

white_bishop = "B"
black_bishop = "b"

white_knight = "N"
black_knight = "n"

white_rook = "R"
black_rook = "r"

white = "W"
black = "B"

# I believe everything can be captured with the exception of the gorilla
capturable_white = {white_serpent, white_old_woman, white_grand_empress, white_prince_joey, 
                white_catapult, white_golf_cart, white_time_machine,
                white_beekeeper, white_king, white_king_with_jet, white_pawn,
                white_bishop, white_knight, white_rook}

capturable_black = {black_serpent, black_old_woman, black_grand_empress, black_prince_joey, 
                black_catapult, black_golf_cart, black_time_machine,
                black_beekeeper, black_king, black_king_with_jet, black_pawn,
                black_bishop, black_knight, black_rook}

flingable_white = {white_serpent, white_old_woman, white_grand_empress, white_prince_joey, 
                white_catapult, white_gorilla, white_golf_cart,
                white_beekeeper, white_king, white_king_with_jet, white_pawn,
                white_bishop, white_knight, white_rook}

flingable_black = {black_serpent, black_old_woman, black_grand_empress, black_prince_joey, 
                black_catapult, black_gorilla, black_golf_cart,
                black_beekeeper, black_king, black_king_with_jet, black_pawn,
                black_bishop, black_knight, black_rook}

fling_onto_white = {white_serpent, white_old_woman, white_grand_empress, white_prince_joey, 
                white_catapult, white_golf_cart, white_time_machine,
                white_beekeeper, white_king_with_jet, white_pawn,
                white_bishop, white_knight, white_rook}

fling_onto_black = {black_serpent, black_old_woman, black_grand_empress, black_prince_joey, 
                black_catapult, black_golf_cart,
                black_beekeeper, black_king_with_jet, black_pawn,
                black_bishop, black_knight, black_rook}

poisonable_white = {white_serpent, white_old_woman, white_grand_empress, white_prince_joey, 
                white_catapult, white_gorilla, white_beekeeper, white_king, white_king_with_jet, white_pawn,
                white_bishop, white_knight, white_rook}

poisonable_black = {black_serpent, black_old_woman, black_grand_empress, black_prince_joey, 
                black_catapult, black_gorilla, black_beekeeper, black_king, black_king_with_jet, black_pawn,
                black_bishop, black_knight, black_rook}

white_pieces = {white_serpent, white_old_woman, white_grand_empress, white_prince_joey, 
                white_catapult, white_gorilla, white_golf_cart, white_time_machine,
                white_beekeeper, white_king, white_king_with_jet, white_pawn,
                white_bishop, white_knight, white_rook}

black_pieces = {black_serpent, black_old_woman, black_grand_empress, black_prince_joey, 
                black_catapult, black_gorilla, black_golf_cart, black_time_machine,
                black_beekeeper, black_king, black_king_with_jet, black_pawn,
                black_bishop, black_knight, black_rook}


"""
Takes a board string and saves it in memory as numpy array + move
"""
def parse_board_string(board_string: str):

    num_one = 0
    num_two = 0
    num_three = 0

    lines = [line.strip() for line in board_string.strip().splitlines()]

    if not lines:
        raise ValueError( "Input string is empty." )

    if len(lines) != num_files_lines:
        raise ValueError( "Wrong number of input lines" )

    data = np.empty((board_rows, board_columns), dtype = '<U1')

    ## pop off trailing numbers
    num_three = lines.pop(14)
    num_two = lines.pop(13)
    num_one = lines.pop(12)
    
    ## pop off the player who moves next
    player_to_move = lines.pop(0)
    
    if player_to_move != "W" and player_to_move != "B":
        raise ValueError("First line must be W or B")

    # put board into array
    for i, line in enumerate(lines):
        data[ i, : ] = list(line)

    return player_to_move, data, num_one, num_two, num_three


"""
Takes the board values and writes them out to the proper string format
"""
def create_board_string(player_to_move, data, num_one, num_two, num_three):

    lines = []
    lines = [''.join( row.tolist( ) ) for row in data]
    lines.insert(0, player_to_move)
    lines.append(num_one)
    lines.append(num_two)
    lines.append(num_three)

    return "\n".join(lines)


class Board:

    def __init__(self, input_str):
        self.player_move, self.board, self.int_one, self.int_two, self.int_three = parse_board_string(input_str)
    
    def __str__(self):
        return create_board_string(self.player_move, self.board, self.int_one, self.int_two, self.int_three)
    
    def get_white(self):
        return True


def in_bounds(y, x):

    if (x >= 0 and x < 11) and (y >= 0 and y < 11):
        return True
    
    return False

"""
Determines if the piece at the specified location can be captured
"""
def can_capture(board, y, x, piece):

    occupied_piece = board[y][x]

    if piece in white_pieces:
        if occupied_piece in capturable_black:
            print(f"{piece} can capture {occupied_piece} at {y},{x}")
            return True

    elif piece in black_pieces:
        if occupied_piece in capturable_white:
            print(f"{piece} can capture {occupied_piece} at {y},{x}")
            return True
    else:
        print("Error")

    return False

    
"""

"""
def is_occupied(board, y, x):
    
    # print(f"Is occupied {y}, {x}")
    if board[y][x] == empty or board[y][x] == transporter or board[y][x] == jet_pack:
        return False
    
    return True

def is_swarmed(board, y, x, piece):

    if piece in white_pieces:
        adj_pieces = get_eight_square_pieces(board, y, x)
        
        # print(piece, y, x)
        for adj in adj_pieces:
            # print (adj[0], adj[1], adj[2])
            if adj[0] == black_beekeeper:
                # print(f"{piece} cannot move to {y} {x} because it is part of swarm")
                return True

    elif piece in black_pieces:
        adj_pieces = get_eight_square_pieces(board, y, x)
        
        for adj in adj_pieces:
            if adj[0] == white_beekeeper:
                # print(f"{piece} cannot move to {y} {x} because it is part of swarm")
                return True
    
    return False

"""
Refills an empty space with empty/transporter/or jetpack
"""
def refill_empty_space(board, y, x):

    if y == 3 and x == 1:
        board.board[y][x] = transporter
    elif y == 7 and x == 1:
        board.board[y][x] = transporter
    elif y == 3 and x == 9:
        board.board[y][x] = transporter
    elif y == 7 and x == 9:
        board.board[y][x] = transporter
    elif y == 5 and x == 5:
        board.board[y][x] = jet_pack
    else:
        board.board[y][x] = empty

"""

"""
# def old_woman_to_grand_empress(board, old_woman, coord_list):

#     # print ("Checking for adj old_woman")
#     for coord in coord_list:
#         y = coord[0]
#         x = coord[1]
        
#         if board.board[y][x] == old_woman:
            
#             if old_woman == white_old_woman:
#                 # print("Changing old woman to grand empress")
#                 board.board[y][x] = white_grand_empress
#                 # print(board.board)
#                 return True
#             elif old_woman == black_old_woman:
#                 # print("Changing old woman to grand empress")
#                 board.board[y][x] = black_grand_empress
#                 # print(board.board)
#                 return True
    
#     return False

"""
Returns the coordinates adjacent to poisoned piece but not adjacent to serpent
"""
# def check_for_adj_old_woman(board, piece_y, piece_x, serpent, serpent_y, serpent_x):

#     piece_eight_square = get_eight_square(piece_y, piece_x)
#     serpent_eight_square = get_eight_square(serpent_y, serpent_x)

#     # find everything adj to poisoned piece that is not adj to serpent
#     piece_adj_not_in_serp_adj = list(set(piece_eight_square) - set(serpent_eight_square))
#     piece_adj_not_in_serp_adj.remove((serpent_y, serpent_x))

#     # print(piece_adj_not_in_serp_adj)

#     if serpent == white_serpent:
#         return old_woman_to_grand_empress(board, black_old_woman, piece_adj_not_in_serp_adj)
#     elif serpent == black_serpent:
#         return old_woman_to_grand_empress(board, white_old_woman, piece_adj_not_in_serp_adj)


def check_for_adj_old_woman_simplified(board, piece_y, piece_x, serpent):

    piece_eight_square = get_eight_square(piece_y, piece_x)
    # print(piece_y, piece_x)
    # print(piece_eight_square)

    for piece in piece_eight_square:
        if serpent == black_serpent and board.board[piece[0]][piece[1]] == white_old_woman:
            # print("Convert white old woman to grand empress")
            return True
        elif serpent == white_serpent and board.board[piece[0]][piece[1]] == black_old_woman:
            # print("Convert black old woman to grand empress")
            return True

    return False

"""
function for checking if eight square of a certain sqaure is poisoned
"""
def remove_poison_eight_square(board, y, x, piece):

    pieces = get_eight_square_pieces(board, y, x)

    if piece == white_grand_empress or piece == white_serpent:

        for _piece in pieces:
                        
            _piece_type = _piece[0]
            _piece_y = _piece[1]
            _piece_x = _piece[2]
            
            if _piece_type in poisonable_black:
                refill_empty_space(board, _piece_y, _piece_x)
    
    if piece == black_grand_empress or piece == black_serpent:

        for _piece in pieces:
                        
            _piece_type = _piece[0]
            _piece_y = _piece[1]
            _piece_x = _piece[2]
            
            if _piece_type in poisonable_white:
                refill_empty_space(board, _piece_y, _piece_x)


"""
Serpent moves, poisoning and creation of grand empress
"""
def move_serpent(board, y, x, piece):

    new_boards = []
    possible_moves = get_eight_square(y, x)

    for i, move in enumerate(possible_moves):
        
        new_y = move[0]
        new_x = move[1]
        
        if is_swarmed(board, new_y, new_x, piece) == True:
            continue

        if is_occupied(board.board, new_y, new_x) == False:
            
            new_board = new_board_creation(board, y, x, new_y, new_x, piece)
            # print(new_board)
            new_boards.append(new_board)
            
            pieces = get_eight_square_pieces(new_board, new_y, new_x)

            # if piece == white_serpent:
                
            #     # remove poisoned pieces first
            #     for _piece in pieces:
                    
            #         _piece_type = _piece[0]
            #         _piece_y = _piece[1]
            #         _piece_x = _piece[2]
                    
            #         if _piece_type in poisonable_black:
            #             refill_empty_space(new_board, _piece_y, _piece_x)

            #     # check for old woman being adjecent to removed pieces    
            #     for _piece in pieces:
                    
            #         _piece_type = _piece[0]
            #         _piece_y = _piece[1]
            #         _piece_x = _piece[2]        

            #         if check_for_adj_old_woman(new_board, _piece_y, _piece_x, piece, new_y, new_x) == True:
            #             # print("Found adjecent old women")
            #             # also remove serpent when there is adj old woman
            #             refill_empty_space(new_board, new_y, new_x)
            #             break

            # if piece == black_serpent:
                
            #     for _piece in pieces:
                    
            #         _piece_type = _piece[0]
            #         _piece_y = _piece[1]
            #         _piece_x = _piece[2]
                    
            #         if _piece_type in poisonable_white:
            #             refill_empty_space(new_board, _piece_y, _piece_x)

            #     # check for old woman being adjecent to removed pieces    
            #     for _piece in pieces:
                    
            #         _piece_type = _piece[0]
            #         _piece_y = _piece[1]
            #         _piece_x = _piece[2]        

            #         if check_for_adj_old_woman(new_board, _piece_y, _piece_x, piece, new_y, new_x) == True:
            #             # print("Found adjecent old women")
            #             # also remove serpent when there is adj old woman
            #             refill_empty_space(new_board, new_y, new_x)
            #             break

            
    # for board in new_boards:
        # print(board.board)
    return new_boards


"""
This is for king, joey, and old woman and beekeeper since they share the 
same move and capture logic
"""
def moves_and_captures_like_king(board, y, x, piece):

    new_boards = []
    possible_moves = get_eight_square(y, x)

    for move in possible_moves:
        new_y = move[0]
        new_x = move[1]
    
        if is_swarmed(board, new_y, new_x, piece) == True:
            continue

        if is_occupied(board.board, new_y, new_x) == False:
            # print(f"{piece} can move to {new_y}, {new_x}")
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))
        
        elif can_capture(board.board, new_y, new_x, piece) == True:
            # print(f"{piece} can capture to {new_y}, {new_x}")
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))
    
    # for board in new_boards:
        # print(board.board)

    return new_boards

"""
Since this function shares logic with king move, used shared function
"""
def move_old_woman(board, y, x, piece):
    return (moves_and_captures_like_king(board, y, x, piece))


def create_board_and_poison(board, y, x, move_y, move_x, piece):
    new_board = new_board_creation(board, y, x, move_y, move_x, piece)
    remove_poison_eight_square(new_board, move_y, move_x, piece)
    return new_board


"""
Used to check what's in the poison radius of both the serpent and the
grand empress. Also for serpent checks for promotion of old woman to grand empress
"""
def poison_function(board):

    black_to_remove = []
    white_to_remove = []

    convert_white_old_woman = False
    convert_black_old_woman = False

    for i, row in enumerate(board.board):
        for j, piece in enumerate(row):
            if piece == white_serpent or piece == white_grand_empress:
                
                _pieces = get_eight_square_pieces(board, i, j)
                for _piece in _pieces:
                    _piece_type = _piece[0]
                    _piece_y = _piece[1]
                    _piece_x = _piece[2]
            
                    if _piece_type in poisonable_black:
                        black_to_remove.append((_piece_y, _piece_x))
                        if piece == white_serpent:
                            if check_for_adj_old_woman_simplified(board, _piece_y, _piece_x, piece):
                                convert_black_old_woman = True
                          
                        
    
    for i, row in enumerate(board.board):
        for j, piece in enumerate(row):
            if piece == black_serpent or piece == black_grand_empress:

                _pieces = get_eight_square_pieces(board, i, j)
                for _piece in _pieces:
                    _piece_type = _piece[0]
                    _piece_y = _piece[1]
                    _piece_x = _piece[2]
            
                    if _piece_type in poisonable_white:
                        white_to_remove.append((_piece_y, _piece_x))
                        if piece == black_serpent:
                            if check_for_adj_old_woman_simplified(board, _piece_y, _piece_x, piece):
                                convert_white_old_woman = True

    for square in black_to_remove:
        refill_empty_space(board, square[0], square[1])
    
    for square in white_to_remove:
        refill_empty_space(board, square[0], square[1])

    for i, row in enumerate(board.board):
        for j, square in enumerate(row):
            if square == white_old_woman and convert_white_old_woman == True:
                board.board[i][j] = white_grand_empress
                # print("convert white old woman to grand empress")
            if square == black_old_woman and convert_black_old_woman == True:
                # print("converting black old woman to grand empress")
                board.board[i][j] = black_grand_empress


"""
Grand empress moves like bishop, rook, and knight
"""
def move_grand_empress(board, y, x, piece):

    new_boards = []

    diagonal_moves = get_diagonal_moves(y, x)
    horizontal_moves = get_horizontal_moves(y, x)
    knight_like_moves = get_knight_moves(y, x)

    for direction in diagonal_moves:
        for move in direction:
        
            move_y = move[0]
            move_x = move[1]
            if is_occupied(board.board, move_y, move_x) == False:
                if is_swarmed(board, move_y, move_x, piece) == False:
                    # print(f"Move empress to : {move_y} {move_x}")
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
            else:
                if can_capture(board.board, move_y, move_x, piece) == True:
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
                break
    
    for direction in horizontal_moves:
        for move in direction:

            move_y = move[0]
            move_x = move[1]

            if is_occupied(board.board, move_y, move_x) == False :
                if is_swarmed(board, move_y, move_x, piece) == False:
                    # print(f"Move empress to : {move_y} {move_x}")
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
            else:
                if can_capture(board.board, move_y, move_x, piece) == True:
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
                break
    
    
    for move in knight_like_moves:

        move_y = move[0]
        move_x = move[1]

        if is_occupied(board.board, move_y, move_x) == False and is_swarmed(board, move_y, move_x, piece) == False:
            # print(f"Move empress to : {move_y} {move_x}")
            new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
        elif can_capture(board.board, move_y, move_x, piece) == True:
            new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))

    # for board in new_boards:
        # print (board)

    return new_boards


"""
Pawns have their own seperate logic because they move and capture in different ways
Not a lot of code can be shared with other pieces
"""
def move_pawn(board, y, x, piece):
    
    b = board.board
    # print("Checking white pawns")
    new_boards = []

    if piece == white_pawn:

        ## can move two spaces from starting position
        if y == 1:
            if is_occupied(b, y+1, x) == False and is_occupied(b, y+2, x) == False and is_swarmed(board, y+2, x, piece) == False:
                new_boards.append(new_board_creation(board, y, x, y+2, x, piece))
        
        if in_bounds(y+1, x):
            if is_occupied(b, y+1, x) == False and is_swarmed(board, y+1, x, piece) == False:
                new_boards.append(new_board_creation(board, y, x, y+1, x, piece))

        # check if it can capture something to the right
        if in_bounds(y+1, x+1):
            if is_swarmed(board, y+1, x+1, piece) == False and can_capture(b, y+1, x+1, piece) == True:
                new_boards.append(new_board_creation(board, y, x, y+1, x+1, piece))
                # print(f"Pawn is capturing {b[y+1][x+1]}")
        
        # check if it can capture something to the left
        if in_bounds(y+1, x-1):
            if  is_swarmed(board, y+1, x-1, piece) == False and can_capture(b, y+1, x-1, piece) == True:
                new_boards.append(new_board_creation(board, y, x, y+1, x-1, piece))
                # print(f"Pawn is capturing {b[y+1][x-1]}")

    elif piece == black_pawn:

        ## can move two spaces from starting position
        if y == 9:
            if is_occupied(b, y-2, x) == False and is_occupied(b, y-2, x) == False and is_swarmed(board, y-2, x, piece) == False:
                new_boards.append(new_board_creation(board, y, x, y-2, x, piece))

        if in_bounds(y-1, x):
            if is_occupied(b, y-1, x) == False and is_swarmed(board, y-1, x, piece) == False:
                new_boards.append(new_board_creation(board, y, x, y-1, x, piece))

        # check if it can capture something to the right
        if in_bounds(y-1, x+1):
            if is_swarmed(board, y-1, x+1, piece) == False and can_capture(b, y-1, x+1, piece) == True:
                new_boards.append(new_board_creation(board, y, x, y-1, x+1, piece))

        # check if it can capture something to the left
        if in_bounds(y-1, x-1):
            if is_swarmed(board, y-1, x-1, piece) == False and can_capture(b, y-1, x-1, piece) == True:
                new_boards.append(new_board_creation(board, y, x, y-1, x-1, piece))


    # check if the pawn is at the end of the board is is a time machine
    for new_board in new_boards:
        for i, _piece in enumerate(new_board.board[0]):
            if new_board.board[0][i] == black_pawn:
                new_board.board[0][i] = black_time_machine
                # print("\nConverting black pawn to time machine\n")
        
        for i, _piece in enumerate(new_board.board[10]):
            if new_board.board[10][i] == white_pawn:
                new_board.board[10][i] = white_time_machine
                # print("\nConverting white pawn to time machine\n")

    # for board in new_boards:
        # print (board)

    return new_boards


"""
Checks if an object can be landed on
"""
def can_recieve_fling(flung_piece, flung_onto_piece):

    if flung_piece in white_pieces and flung_onto_piece in fling_onto_black:
        return True
    
    if flung_piece in black_pieces and flung_onto_piece in fling_onto_white:
        return True


    
"""
Calculates where things can get flung to
"""
def fling_logic(board, cat_y, cat_x, piece, obj_y, obj_x):

    # print(cat_y, cat_x, obj_y, obj_x)
    new_boards = []

    diff_y = cat_y - obj_y
    diff_x = cat_x - obj_x

    # print(diff_y, diff_x)

    # fling_iterator(board, cat_y, cat_x, piece, dir_y, dir_x)

    new_y = cat_y + diff_y
    new_x = cat_x + diff_x
    
    while (in_bounds(new_y, new_x) == True):

        ## check if can fling there
        if is_occupied(board.board, new_y, new_x) == False:
            # print(f"Can fling {piece} to {new_y} {new_x}")
            new_boards.append(new_board_creation(board, obj_y, obj_x, new_y, new_x, piece))
        elif can_recieve_fling(piece, board.board[new_y][new_x]) == True:
            new_boards.append(new_board_creation(board, obj_y, obj_x, new_y, new_x, piece))
            # print(f"Can fling {piece} to {new_y}, {new_x} and capture {board.board[new_y][new_x]}")

        if (diff_y > 0):
            diff_y += 1
        elif (diff_y < 0):
            diff_y -= 1
        
        if (diff_x > 0):
            diff_x += 1
        elif (diff_x < 0):
            diff_x -= 1

        new_y = cat_y + diff_y
        new_x = cat_x + diff_x

    # for board in new_boards:
        # print(board)    

    return new_boards
        

"""
Moves that catapult as well as calculating where/what it can fling
"""
def move_catapult(board, y, x, piece):

    new_boards = []
    possible_moves = get_eight_square(y, x)

    # check where it can move - in cannot capture so move only
    for move in possible_moves:

        obj_y = move[0]
        obj_x = move[1]

        if is_occupied(board.board, move[0], move[1]) == False and is_swarmed(board, move[0], move[1], piece) == False:
            # print(f"{piece} can move to {obj_y}, {obj_x}")
            new_boards.append(new_board_creation(board, y, x, move[0], move[1], piece))
        elif is_occupied(board.board, move[0], move[1]) == True:
            if piece == white_catapult and board.board[obj_y][obj_x] in flingable_white:
                # print(f"{piece} can fling {board.board[obj_y][obj_x]}")
                new_boards.extend(fling_logic(board, y, x, board.board[obj_y][obj_x], obj_y, obj_x))

            if piece == black_catapult and board.board[obj_y][obj_x] in flingable_black:
                # print(f"{piece} can fling {board.board[obj_y][obj_x]}")
                new_boards.extend(fling_logic(board, y, x, board.board[obj_y][obj_x], obj_y, obj_x))

    # for board in new_boards:
        # print(board)

    return new_boards

"""
Gorilla move -> gorilla can push another peace that is not a gorilla
"""
def move_gorilla(board, y, x, piece):

    new_boards = []
    moves = get_eight_square(y, x)

    for move in moves:

        new_y = move[0]
        new_x = move[1]

        if is_swarmed(board, new_y, new_x, piece) == True:
            continue

        if is_occupied(board.board, new_y, new_x) == False:
            # print("Move gorilla to ", new_y, new_x)
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))
        else:
            
            pushed_piece = board.board[new_y][new_x]
            
            if pushed_piece != black_gorilla and pushed_piece != white_gorilla:
            
                y_change = new_y - y
                x_change = new_x - x
                new_new_y = new_y + y_change
                new_new_x = new_x + x_change
                
                # print(f"{pushed_piece} {y_change} {x_change}")

                if in_bounds(new_new_y, new_new_x):
                    if board.board[new_new_y][new_new_x] != black_gorilla and board.board[new_new_y][new_new_x] != white_gorilla:
                        # print(f"Gorilla pushes {pushed_piece} from {new_y},{new_x} to {new_new_y, new_new_x}")
                        new_board = new_board_creation(board, y, x, new_y, new_x, piece)
                        new_board.board[new_new_y][new_new_x] = pushed_piece
                        new_boards.append(new_board)

    # for board in new_boards:
        # print(board)
    
    return new_boards

"""
golf cart can only move left and right when it's not charged
"""
def move_golf_cart(board, y, x, piece):

    new_boards = []

    if in_bounds(y, x-1):
        if is_occupied(board.board, y, x-1) == False:
            # print(f"{piece} can move to ", y, x-1)
            new_boards.append(new_board_creation(board, y, x, y, x-1, piece))
        else:
            if can_capture(board.board, y, x-1, piece):
                # print(f"{piece} can capture to ", y, x-1)
                new_boards.append(new_board_creation(board, y, x, y, x-1, piece))
    
    if in_bounds(y, x+1):
        if is_occupied(board.board, y, x+1) == False:
            # print(f"{piece} can move to ", y, x+1)
            new_boards.append(new_board_creation(board, y, x, y, x+1, piece))
        else:
            if can_capture(board.board, y, x+1, piece):
                # print(f"{piece} can capture to ", y, x+1)
                new_boards.append(new_board_creation(board, y, x, y, x+1, piece))

    # for board in new_boards:
        # print(board)

    return new_boards

"""
Beekeeper can re-use the kings movement logic.. check to see if something is 
paralyzed belongs in main loop
Also have to check when generating moves for other characters that they 
don't move into the swarm spaced
"""
def move_beekeeper(board, y, x, piece):

    new_boards = moves_and_captures_like_king(board, y, x, piece)
    return new_boards


def move_king(board, y, x, piece):
    
    new_boards = moves_and_captures_like_king(board, y, x, piece)

    for board in new_boards:
        if board.board[5][5] == piece:
            # print("King gets jetpack")
            if piece == white_king:
                board.board[5][5] = white_king_with_jet
            elif piece == black_king:
                board.board[5][5] = black_king_with_jet
            else:
                print ("Error")
    
    # for board in new_boards:
        # print(board.board)

    return new_boards


def get_diagonal_moves(y, x):
    
    # max_y = 11 - y
    # max_x = 11 - x

    # iteration_max = max(max_y, max_x)
    # print(iteration_max)

    possible_moves = []
    up_left_list = []
    down_left_list = []
    up_right_list = []
    down_right_list = []
    # print (y, x)

    for i in range(1, 11):

        down_right = (y+i, x+i)
        if in_bounds(down_right[0], down_right[1]) == True:
            down_right_list.append(down_right)

        down_left = (y+i, x-i)
        if in_bounds(down_left[0], down_left[1]) == True:
            down_left_list.append(down_left)

        up_right = (y-i, x+i)
        if in_bounds(up_right[0], up_right[1]) == True:
            up_right_list.append(up_right)
        
        up_left = (y-i, x-i)
        if in_bounds(up_left[0], up_left[1]) == True:
            up_left_list.append(up_left)

    possible_moves.append(down_right_list)
    possible_moves.append(down_left_list)
    possible_moves.append(up_right_list)
    possible_moves.append(up_left_list)

    # print(possible_moves)
    return possible_moves

def get_horizontal_down_moves(y, x):

    move_list = []

    for i in range(1, 11):

        new_y = y + i
        if in_bounds(new_y, x):
            move_list.append((new_y, x))
        else:
            break
    
    return move_list

def get_horizontal_up_moves(y, x):

    move_list = []
    
    for i in range(1, 11):
        
        new_y = y - i
        if in_bounds(new_y, x):
            move_list.append((new_y, x))
        else:
            break
    
    return move_list

"""
Returns a list of list containing each directions horizontal moves
"""
def get_horizontal_moves(y, x):

    possible_moves = []
    left_list = []
    right_list = []
    up_list = []
    down_list = []

    for i in range(1, 11):

        right = (y, x+i)
        if in_bounds(right[0], right[1]) == True:
            right_list.append(right)

        left = (y, x-i)
        if in_bounds(left[0], left[1]) == True:
            left_list.append(left)

        down = (y-i, x)
        if in_bounds(down[0], down[1]) == True:
            down_list.append(down)
        
        up = (y+i, x)
        if in_bounds(up[0], up[1]) == True:
            up_list.append(up)

    possible_moves.append(right_list)
    possible_moves.append(left_list)
    possible_moves.append(down_list)
    possible_moves.append(up_list)
    
    # print(possible_moves)
    return possible_moves

"""
Shared function because both bishop and King with Jet Pack move with same logic
"""
def moves_like_bishop(board, y, x, square):
   
    new_boards = []
    diagonal_moves = get_diagonal_moves(y, x)

    for diagonal in diagonal_moves:
        # print(diagonal)
        
        for move in diagonal:
            
            move_y = move[0]
            move_x = move[1]
            
            ## not occupied generate move to this spot
            if is_occupied(board.board, move_y, move_x) == False:
                # print(f"{square} can move to:", move_y, move_x)
                if is_swarmed(board, move_y, move_x, square) == False:
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, square))

            ## occupied see if it's capturable
            elif can_capture(board.board, move_y, move_x, square) == True:
                new_boards.append(new_board_creation(board, y, x, move_y, move_x, square))
                break # since we can't keep taking in a row

            else: 
                break
    
    # for board in new_boards:
        # print(board)

    return new_boards


"""
Moves bishop, uses utility function because others will move this way too
"""
def move_bishop(board, y, x, square):
    return moves_like_bishop(board, y, x, square)


"""
Moves King with Jet Pack, calls utility function since it moves like bishop
"""
def move_king_with_jetpack(board, y, x, square):
    return moves_like_bishop(board, y, x, square)


def get_knight_moves(y, x):

    moves = []
    
    potential_moves = [(y+2, x+1), (y+2, x-1), (y-2, x+1), (y-2, x-1), 
            (y+1, x+2), (y+1, x-2), (y-1, x+2), (y-1, x-2)]

    for move in potential_moves:
        if in_bounds(move[0], move[1]):
            moves.append(move)

    return moves

"""
Calculates the knights possible moves
"""
def move_knight(board, y, x, piece):

    possible_moves = get_knight_moves(y, x)
    
    new_boards = []
    moves_in_bounds = []

    for possible_move in possible_moves:
        if in_bounds(possible_move[0], possible_move[1]) == True:
            moves_in_bounds.append((possible_move[0], possible_move[1]))
    
    for move_in_bounds in moves_in_bounds:
        new_y = move_in_bounds[0]
        new_x = move_in_bounds[1]
        
        if is_swarmed(board, new_y, new_x, piece) == True:
            continue
        
        ## check if the spot is unoccupied
        if is_occupied(board.board, new_y, new_x) == False:
            # print(f"Knight can move to {new_y}, {new_x}")
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))
        
        ## otherwise see if something capturable resides there
        elif can_capture(board.board, new_y, new_x, piece) == True:
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))

    # for board in new_boards:
        # print(board)

    return new_boards

"""
Move rook
"""
def move_rook(board, y, x, piece):

    new_boards = []
    horizontal_moves = get_horizontal_moves(y, x)

    # print(horizontal_moves)

    for horizontal in horizontal_moves:
        # print(diagonal)
        
        for move in horizontal:
            
            move_y = move[0]
            move_x = move[1]
            
            ## not occupied generate move to this spot
            if is_occupied(board.board, move_y, move_x) == False:
                # print(f"{piece} can move to:", move_y, move_x)
                if is_swarmed(board, move_y, move_x, piece) == False:
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
            
            ## occupied see if it's capturable
            else:
                if can_capture(board.board, move_y, move_x, piece) == True:
                    new_boards.append(new_board_creation(board, y, x, move_y, move_x, piece))
                break
    
    # for board in new_boards:
        # print(board)

    return new_boards




"""
Moves prince joey and returns list of boards with his possible moves
Uses same logic as king, so call shared function
"""
def move_prince_joey(board, y, x, piece):
    return moves_and_captures_like_king(board, y, x, piece)
    
def new_board_creation(old_board, old_y, old_x, new_y, new_x, piece):

    new_board = Board(str(old_board))
    
    # change player move
    if new_board.player_move == white:
        new_board.player_move = black
    elif new_board.player_move == black:
        new_board.player_move = white
    
    new_board.board[new_y][new_x] = piece
    refill_empty_space(new_board, old_y, old_x)
    return new_board



"""
Returns the pieces surronding a specified point on the board on a list
"""
def get_eight_square_pieces(board, y, x):

    eight_square = [(y-1, x), (y-1, x+1), (y, x+1), (y+1, x+1), 
                    (y+1, x), (y+1, x-1), (y,x-1), (y-1, x-1)]
    
    eight_square_pieces = []

    for square in eight_square:
        if in_bounds(square[0], square[1]) == True:
            if is_occupied(board.board, square[0], square[1]) == True:
                eight_square_pieces.append((board.board[square[0], square[1]], square[0], square[1]))

    return eight_square_pieces


"""
Returns the 8 square co-ordinates around specified y,x
"""
def get_eight_square(y, x):

    eight_square = [(y-1, x), (y-1, x+1), (y, x+1), (y+1, x+1), 
                    (y+1, x), (y+1, x-1), (y,x-1), (y-1, x-1)]
    in_bounds_eight_square = []


    for square in eight_square:
        if in_bounds(square[0], square[1]) == True:
            in_bounds_eight_square.append((square[0], square[1]))

    # print(in_bounds_eight_square)

    return in_bounds_eight_square

"""
Temporarily return False
"""
def is_paralyzed(board, y, x, piece):
    
    adj_pieces = get_eight_square_pieces(board, y, x)

    # poisonable and paralyzable work the same way
    if piece in white_pieces and piece in poisonable_white:

        for adj_piece in adj_pieces:
            if adj_piece[0] == black_beekeeper:
                # print(f"{piece} is paralyzed and can't move")
                return True

    if piece in black_pieces and piece in poisonable_black:
        
        for adj_piece in adj_pieces:
            if adj_piece[0] == white_beekeeper:
                # print(f"{piece} is paralyzed and can't move")
                return True
        
    return False




def move_carts(board, move_white, move_black):
    
    white_cart_moves = []
    black_cart_moves = []

    white_pos = (-1,-1)
    black_pos = (-1,-1)
    
    for i, row in enumerate(board.board):
        for j, square in enumerate(row):
            if square == white_golf_cart:
                if i < 5:
                    white_cart_moves = get_horizontal_down_moves(i,j)
                    white_pos = (i,j)
                if i > 5:
                    white_cart_moves = get_horizontal_up_moves(i,j)
                    white_pos = (i,j)

            if square == black_golf_cart:
                if i > 5:
                    black_cart_moves = get_horizontal_up_moves(i,j)
                    black_pos = (i,j)
                if i < 5:
                    black_cart_moves = get_horizontal_down_moves(i,j)
                    black_pos = (i,j)

    # print(white_cart_moves)
    # print(black_cart_moves)
    final_white_y = -1
    final_black_y = -1
    
    if move_white == True:
        for i, square in enumerate(white_cart_moves):
            refill_empty_space(board, square[0], square[1])
            final_white_y = square[0]

        # safety checks
        if white_pos[0] != -1 and white_pos[1] != -1 and final_white_y != -1:
            refill_empty_space(board, white_pos[0], white_pos[1])
            board.board[final_white_y][white_pos[1]] = white_golf_cart

    if move_black == True:
        for i, square in enumerate(black_cart_moves):
            refill_empty_space(board, square[0], square[1])
            final_black_y = square[0]
    
        # safety checks
        if black_pos[0] != -1 and black_pos[1] != -1 and final_black_y != -1:
            refill_empty_space(board, black_pos[0], black_pos[1])
            board.board[final_black_y][black_pos[1]] = black_golf_cart

    # if both are in the same row, draw over both
    if move_white == True and move_black == True:
        if (black_pos[1] != -1 and black_pos[1] == white_pos[1]):
            refill_empty_space(board, final_black_y, black_pos[1])
            refill_empty_space(board, final_white_y, white_pos[1])



def pawn_golf_cart_trigger(board):

    charged_carts = False
    # white_pos = (-1,-1)
    # black_pos = (-1,-1)

    for i, square in enumerate(board.board[5]):
        if square == white_pawn or square == black_pawn:
            charged_carts = True
            # print("Charge the golf carts")
            break

    if charged_carts == True:
        move_carts(board, True, True)


def time_machine_cart_trigger(board):

    white_cart_move = False
    black_cart_move = False

    for i, row in enumerate(board.board):
        for j, square in enumerate(row):
            if square == white_time_machine:
                white_cart_move = True
            if square == black_time_machine:
                black_cart_move = True
    
    move_carts(board, white_cart_move, black_cart_move)


"""
They move (starting from top right) like: left, down-right, left, up-right
"""
def move_pieces_on_transporters(board):

    # print("\n")
    # print(board)

    row_3_column_9 = board.board[3][9]
    row_7_column_1 = board.board[7][1]
    row_7_column_9 = board.board[7][9]
    row_3_column_1 = board.board[3][1]

    refill_3_9 = True
    refill_7_1 = True
    refill_7_9 = True
    refill_3_1 = True

    if (row_3_column_9 != transporter):
        board.board[3][1] = row_3_column_9
        refill_3_1 = False
    
    if (row_7_column_1 != transporter):
        board.board[3][9] = row_7_column_1
        refill_3_9 = False
    
    if (row_7_column_9 != transporter):
        board.board[7][1] = row_7_column_9
        refill_7_1 = False
    
    if (row_3_column_1 != transporter):
        board.board[7][9] = row_3_column_1
        refill_7_9 = False

    if refill_3_9 == True:
        refill_empty_space(board, 3, 9)

    if refill_7_1 == True:
        refill_empty_space(board, 7, 1)

    if refill_7_9 == True:
        refill_empty_space(board, 7, 9)

    if refill_3_1 == True:
        refill_empty_space(board, 3, 1)

    # print(board)

def explode_prince_joey(board):

    w_j_y = -1
    w_j_x = -1
    b_j_y = -1
    b_j_x = -1

    # print(board)

    for i, row in enumerate(board.board):
        for j, square in enumerate(row):
            
            if board.board[i][j] == white_prince_joey:
                w_j_y = i
                w_j_x = j
            
            if board.board[i][j] == black_prince_joey:
                b_j_y = i
                b_j_x = j
    
    white_row_count = 0
    black_row_count = 0
    for i, row in enumerate(board.board):
        
        if i == w_j_y:
            for j,cell in enumerate(row):
                if board.board[i][j] in white_pieces or board.board[i][j] in black_pieces:
                    white_row_count +=1

        if i == b_j_y:
            for j,cell in enumerate(row):
                if board.board[i][j] in white_pieces or board.board[i][j] in black_pieces:
                    black_row_count +=1
        
    if white_row_count != 0 and white_row_count % 5 == 0:
        # print("White prince joey explodes")
        adj_coords = get_eight_square(w_j_y, w_j_x)
        for adj in adj_coords:
            refill_empty_space(board, adj[0], adj[1])
        refill_empty_space(board, w_j_y, w_j_x)

    if black_row_count != 0 and black_row_count % 5 == 0:
        # print("Black prince joey explodes")
        adj_coords = get_eight_square(b_j_y, b_j_x)
        for adj in adj_coords:
            refill_empty_space(board, adj[0], adj[1])
        refill_empty_space(board, b_j_y, b_j_x)
    
    # print(board)   
    
    

def after_effects(board):

    pawn_golf_cart_trigger(board)
    time_machine_cart_trigger(board)
    move_pieces_on_transporters(board)
    explode_prince_joey(board)

def generate_boards(board):

    new_boards = []

    ## I don't think its necessary to break these into two big if statement but it
    ## can potentially help protect against moving both colours

    if board.player_move == white:
        for i, row in enumerate(board.board):
            for j, square in enumerate(row):
                
                if is_paralyzed(board, i, j, square) == True:
                    continue

                if square == white_serpent:
                    new_boards.extend(move_serpent(board, i, j, square))

                elif square == white_old_woman:
                    new_boards.extend(move_old_woman(board, i, j, square))
                
                elif square == white_grand_empress:
                    new_boards.extend(move_grand_empress(board, i, j, square))

                elif square == white_prince_joey:
                    new_boards.extend(move_prince_joey(board, i, j, square))
                
                elif square == white_catapult:
                    new_boards.extend(move_catapult(board, i, j, square))
                
                elif square == white_gorilla:
                    new_boards.extend(move_gorilla(board, i ,j, square))

                elif square == white_golf_cart:
                    new_boards.extend(move_golf_cart(board, i, j, square))
                
                elif square == white_beekeeper:
                    new_boards.extend(move_beekeeper(board, i, j, square))
                
                elif square == white_king:
                    new_boards.extend(move_king(board, i, j, square))

                elif square == white_king_with_jet:
                    new_boards.extend(move_king_with_jetpack(board, i, j, square))
                
                elif square == white_pawn:
                    new_boards.extend(move_pawn(board, i, j, square))

                elif square == white_bishop:
                    new_boards.extend(move_bishop(board, i, j, square))
                
                elif square == white_knight:
                    new_boards.extend(move_knight(board, i, j, square))

                elif square == white_rook:
                    new_boards.extend(move_rook(board, i, j, square))
                
    elif board.player_move == black:
        for i, row in enumerate(board.board):
            for j, square in enumerate(row):

                if is_paralyzed(board, i, j, square) == True:
                    continue

                if square == black_serpent:
                    new_boards.extend(move_serpent(board, i, j, square))

                elif square == black_old_woman:
                    new_boards.extend(move_old_woman(board, i, j, square))
                
                elif square == black_grand_empress:
                    new_boards.extend(move_grand_empress(board, i, j, square))

                elif square == black_prince_joey:
                    new_boards.extend(move_prince_joey(board, i ,j, square))

                elif square == black_catapult:
                    new_boards.extend(move_catapult(board, i, j, square))
                
                elif square == black_gorilla:
                    new_boards.extend(move_gorilla(board, i ,j, square))
                
                elif square == black_golf_cart:
                    new_boards.extend(move_golf_cart(board, i, j, square))
                
                elif square == black_beekeeper:
                    new_boards.extend(move_beekeeper(board, i, j, square))

                elif square == black_king:
                    new_boards.extend(move_king(board, i ,j, square))
                
                elif square == black_king_with_jet:
                    new_boards.extend(move_king_with_jetpack(board, i ,j, square))
                
                elif square == black_pawn:
                    new_boards.extend(move_pawn(board, i, j, square))
                
                elif square == black_bishop:
                    new_boards.extend(move_bishop(board, i, j, square))

                elif square == black_knight:
                    new_boards.extend(move_knight(board, i, j, square))
                
                elif square == black_rook:
                    new_boards.extend(move_rook(board, i, j, square))

    # for board in new_boards:
        # print(str(board))

    # check what's poisoned before after effects
    for i, board in enumerate(new_boards):
        # print(i)
        poison_function(board)

    for new_board in new_boards:
        after_effects(new_board)         

    print(len(new_boards))

    return new_boards


def write_boards_to_file(boards):

    for i, board in enumerate(boards):

        if i < 10:
            num_string = "00" + str(i)
        elif i < 100:
            num_string = "0" + str(i)
        else:
            num_string = str(i)
        
        file_string = "board." + num_string
        
        with open(file_string, "w") as file:
            file.writelines(str(board))


def main():

    data = sys.stdin.read()
    board = Board(data)

    new_boards = generate_boards(board)
    write_boards_to_file(new_boards)

    # print(board)
    ## some test stuff to test after effects seperatly
    # explode_prince_joey(board)
    # pawn_golf_cart_trigger(board)
    # time_machine_cart_trigger(board)


if __name__ == "__main__":
    main()




## two prince joeys in the same row and the number is divisible by 5, both explode but 
## the board configuration must be saved

##

# 2. if something lands on teleporter, it will teleport at the end of each move until its 
# manually moved off teleporter space, correct?
# Otherwise we need to store more information 

# 3. catapult swings over, correct? yes

# W vs B - capital letter = White - small letter = Black

# from lecture
# TODO:
# ./a3 < board.txt

##
# need executable
# make bash script
# bash script can include python3 programName

# also can use #!/pathtopyhton/python3

## TODO: move into poison area allowed or not? calculate poisoned things as after effect or immediately?
## TODO: remember to add serpent poisons when they enter serpent radious
## TODO: is old woman adj only or adj and not in serpents radious
## TODO: confirm if there is a gorilla there that it doesn't push
## TODO: does gorilla push something into the bee swarm.. can gorilla be paralyzed - yes i believe so
## TODO: potentially test boundaries more, I don't want the program to crash
## TODO: can't fling onto king, what about king with jetpack?
## TODO: double check after effects outside of main loop
## TODO: pawn position for after effect.. says 5 rows forward but also says middle row
## TODO: can golf cart be outside of top or bottom row, how does it behave?
## TODO: what do we do if it's in the middle row

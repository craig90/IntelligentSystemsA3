import sys;
import numpy as np;
from enum import Enum

num_files_lines = 15
board_rows = 11
board_columns = 11

empty = "."
transporter = "*"

white_knight = "N"
black_knight = "n"

white_pawn = "P"
black_pawn = "p"

white = "W"
black = "B"

# TODO: add the rest of the capturable pieces
capturable_white = {white_knight, white_pawn}
capturable_black = {black_knight, black_pawn}

white_pieces = {white_knight, white_pawn}
black_pieces = {black_knight, black_pawn}


class Player(Enum):
    WHITE = 1
    BLACK = 2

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
        # print(self.player_move)
        # print(self.board)
        # print(self.int_one)
        # print(self.int_two)
        # print(self.int_three)
        # print(create_board_string(self.player_move, self.board, self.int_one, self.int_two, self.int_three))
        
        
        # self.white_pieces = self.get_pieces()
        # self.black_pieces = self.get_black_pieces()
        # self.white = self.get_white()

    
    def __str__(self):
        return create_board_string(self.player_move, self.board, self.int_one, self.int_two, self.int_three)
    
    def get_white(self):
        return True

# class Piece:

    # letter
    # x
    # y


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
TODO: need to add someting for jetpack
"""
def is_occupied(board, y, x):
    
    # print(f"Is occupied {y}, {x}")
    if board[y][x] == empty or board[y][x] == transporter:
        return False
    
    return True


"""
TODO: going to need to add something for jetpack
"""
def refill_empty_space(board, y, x):

    if y == 3 and x == 1:
        board.board[y][x] = transporter
    elif y == 7 and x == 1:
        board.board[y][x] = transporter
    if y == 3 and x == 9:
        board.board[y][x] = transporter
    if y == 7 and x == 9:
        board.board[y][x] = transporter
    else:
        board.board[y][x] = empty


def move_white_pawn(board, y, x, piece):
    
    b = board.board
    # print("Checking white pawns")
    new_boards = []

    # TODO: is paralyzed - it might be good to check this before getting into this function since it
    # will likely have to be done for all pieces


    ## can move two spaces from starting position
    if y == 1:
        if is_occupied(b, y+2, x) == False:
            # print(f"Pawn can move to 3, {x}")
            new_board = Board(str(board))
            new_board.board[y+2][x]= "P"
            refill_empty_space(new_board, y, x)
            new_boards.append(new_board)
    
    if in_bounds(y+1, x):
        if is_occupied(b, y+1, x) == False:
            # print(f"Pawn can move to {y+1}, {x}")
            new_board = Board(str(board))
            new_board.board[y+1][x] = "P"
            refill_empty_space(new_board, y, x)
            new_boards.append(new_board)

            # add check for teleporter pad and jet pack
            

    # check if it can capture something to the right
    if in_bounds(y+1, x+1):
        if can_capture(b, y+1, x+1, piece) == True:
            pass
            # print(f"Pawn is capturing {b[y+1][x+1]}")
    
    # check if it can capture something to the right
    if in_bounds(y+1, x-1):
        if can_capture(b, y+1, x-1, piece) == True:
            # print(f"Pawn is capturing {b[y+1][x-1]}")
            pass

    ## TODO: check if it can become a time machine

    return new_boards


"""
Calculates the knights possible moves
"""
def move_knight(board, y, x, piece):

    possible_moves = [(y+2, x+1), (y+2, x-1), (y-2, x+1), (y-2, x-1), 
                      (y+1, x+2), (y+1, x-2), (y-1, x+2), (y-1, x-2)]
    
    new_boards = []
    moves_in_bounds = []

    for possible_move in possible_moves:
        if in_bounds(possible_move[0], possible_move[1]) == True:
            moves_in_bounds.append((possible_move[0], possible_move[1]))
    
    for move_in_bounds in moves_in_bounds:
        new_y = move_in_bounds[0]
        new_x = move_in_bounds[1]
        
        ## check if the spot is unoccupied
        if is_occupied(board.board, new_y, new_x) == False:
            print(f"Knight can move to {new_y}, {new_x}")
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))
        
        ## otherwise see if something capturable resides there
        elif can_capture(board.board, new_y, new_x, piece) == True:
            new_boards.append(new_board_creation(board, y, x, new_y, new_x, piece))

    return new_boards
    
    
    
def new_board_creation(old_board, old_y, old_x, new_y, new_x, piece):

    new_board = Board(str(old_board))
    new_board.board[new_y][new_x] = piece
    refill_empty_space(new_board, old_y, old_x)
    return new_board


"""
TODO: is in 8 square
"""

"""
TODO: get 8 square co-ordinates 
"""

"""
Temporarily return False
TODO: This needs to be checked agianst enemy bee keeper
"""
def is_paralyzed():
    return False


def generate_boards(board):

    new_boards = []

    if board.player_move == white:
        for i, row in enumerate(board.board):
            for j, square in enumerate(row):
                
                if square is white and is_paralyzed() == True:
                    continue

                if square == "P":
                    ## TODO is paralyzed?
                    new_boards.extend(move_white_pawn(board, i, j, square))
                
                if square == white_knight:
                    new_boards.extend(move_knight(board, i, j, square))
    
    if board.player_move == black:
        for i, row in enumerate(board.board):
            for j, square in enumerate(row):

                # add black pawn

                if square == black_knight:
                    new_boards.extend(move_knight(board, i, j, square))


    for board in new_boards:
        print(str(board))


def main():

    if len( sys.argv )!=2:
        sys.exit( "Usage: python rushhour2.py puzzle.txt" );
        # TODO: update this for correct usage

    with open( sys.argv[1] ) as fp:
        board = Board( fp.read() );

    generate_boards(board)


if __name__ == "__main__":
    main()




## two prince joeys in the same row and the number is divisible by 5, both explode but 
## the board configuration must be saved

## 
# 1. joey can explode and affect starting sequence.. you have to move joey first or you 
# automatically lose
# Generate all the boards anyway even though most result in king dying

# 2. if something lands on teleporter, it will teleport at the end of each move until its 
# manually moved off teleporter space, correct?
# Otherwise we need to store more information 

# 3. catapult swings over, correct? yes

# 4. if something rests on a transporter do we just print out the piece, not the transporter as well

# W vs B - capital letter = White - small letter = Black

# from lecture
# TODO:
# ./a3 < board.txt

##
# need executable
# make bash script
# bash script can include python3 programName

# also can use #!/pathtopyhton/python3

## read from standard in so you don't have to use a file
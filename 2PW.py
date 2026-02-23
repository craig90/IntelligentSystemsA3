import sys;
import numpy as np;

num_files_lines = 15
board_rows = 11
board_columns = 11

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
    
    if player_to_move != "W" and player_to_move != "w":
        raise ValueError("First line must be W or w")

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
        print(self.player_move)
        print(self.board)
        print(self.int_one)
        print(self.int_two)
        print(self.int_three)
        print(create_board_string(self.player_move, self.board, self.int_one, self.int_two, self.int_three))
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


def main():

    if len( sys.argv )!=2:
        sys.exit( "Usage: python rushhour2.py puzzle.txt" );
        # TODO: update this for correct usage

    with open( sys.argv[1] ) as fp:
        b = Board( fp.read() );




if __name__ == "__main__":
    main()

# class BoardGenerator:

    ## board object

    ## if white cycle through white piecees
    # for piece in white_pieces:

        # kings moves
        # if piece == "K":
            # check 8 square for each valid move, make a new board for each valid move
            

    ## if black cycle through black pieces


    # perform after effects



## two prince joeys in the same row and the number is divisible by 5, both explode but 
## the board configuration must be saved

## 
# ask prof about this
# 1. joey can explode and affect starting sequence.. you have to move joey first or you 
# automatically

# 2. if something lands on teleporter, it will teleport at the end of each move until its 
# manually moved off teleporter space, correct?
# Otherwise we need to store more information 

# 3. catapult swings over, correct?
import chess

def main():
    piece_dict = {}
    fen = input("import a FEN: ")
    board = chess.Board(fen)
    for square, piece in board.piece_map().items():
        print(chess.square_name(square), piece)
        piece_dict[chess.square_name(square)] = piece
    print(piece_dict)
def material_analysis():
    pass

def positional_analysis():
    pass

main()

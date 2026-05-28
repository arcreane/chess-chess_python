from __future__ import annotations  # <-- À METTRE À LA LIGNE 1
from position import Position
from pieces import Rook, Knight, Bishop, Queen, King, Pawn

class Board:
    """Gère la matrice du plateau de jeu et le placement des pièces."""

    def __init__(self):
        # Utilisation d'une structure de liste imbriquée pour la matrice 8x8
        self.matrix = [[None for _ in range(8)] for _ in range(8)]
        self.resetBoard()

    def resetBoard(self):
        """Initialise l'échiquier dans sa configuration standard."""
        # Pièces majeures
        back_row_pieces = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]

        # Placement Noirs (Ligne matrix 0 pour les majeures, 1 pour les pions)
        for col_idx, piece_class in enumerate(back_row_pieces):
            pos = Position.from_matrix_indices(0, col_idx)
            self.matrix[0][col_idx] = piece_class(pos, 1)

            pos_pawn = Position.from_matrix_indices(1, col_idx)
            self.matrix[1][col_idx] = Pawn(pos_pawn, 1)

        # Placement Blancs (Ligne matrix 7 pour les majeures, 6 pour les pions)
        for col_idx, piece_class in enumerate(back_row_pieces):
            pos = Position.from_matrix_indices(7, col_idx)
            self.matrix[7][col_idx] = piece_class(pos, 0)

            pos_pawn = Position.from_matrix_indices(6, col_idx)
            self.matrix[6][col_idx] = Pawn(pos_pawn, 0)

    def getPiece(self, position: Position):
        """Retourne la pièce située à la position donnée, ou None."""
        r, c = position.to_matrix_indices()
        return self.matrix[r][c]

    def getPosition(self, piece: Piece):
        """Retourne la position de la pièce, ou None si elle a été capturée."""
        for r in range(8):
            for c in range(8):
                if self.matrix[r][c] == piece:
                    return Position.from_matrix_indices(r, c)
        return None
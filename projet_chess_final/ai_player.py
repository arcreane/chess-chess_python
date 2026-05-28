from __future__ import annotations
import random
from player import Player
from position import Position

class AIPlayer(Player):
    def __init__(self, name: str, color: int):
        # Appelle le constructeur de la classe Player de base
        super().__init__(name, color)

    def askMove(self, board):
        """Calcule le meilleur coup pour l'IA (mange si possible, sinon joue au hasard)."""
        valid_moves = []

        # 1. On parcourt tout le plateau pour trouver les pièces de l'IA (Noir = 1)
        for r in range(8):
            for c in range(8):
                piece = board.matrix[r][c]
                if piece and piece.color == self.color:
                    start_pos = Position.from_matrix_indices(r, c)

                    # On teste toutes les cases d'arrivée possibles
                    for r2 in range(8):
                        for c2 in range(8):
                            end_pos = Position.from_matrix_indices(r2, c2)

                            # On vérifie si le coup respecte les règles du jeu
                            if piece.isValidMove(end_pos, board):
                                target_piece = board.getPiece(end_pos)
                                if target_piece is None or target_piece.color != self.color:
                                    valid_moves.append(f"{start_pos} {end_pos}")

        if not valid_moves:
            return None

        # 2. INSTINCT OFFENSIF : Est-ce qu'on peut capturer une pièce blanche ?
        for move in valid_moves:
            parts = move.split()
            end_part = parts[1]
            end_pos = Position(end_part[0], int(end_part[1]))

            target_piece = board.getPiece(end_pos)
            if target_piece is not None and target_piece.color == 0:
                print(f"🤖 IA : Mouvement offensif vers {end_part} !")
                return move

                # 3. Choix aléatoire si rien à manger
        return random.choice(valid_moves)
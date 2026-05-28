from __future__ import annotations
import random
from position import Position

class Player:
    """Représente un joueur humain."""

    def __init__(self, name: str, color: int):
        self.name = name
        self.color = color  # 0 = Blanc, 1 = Noir

    def askMove(self, board, selected_move=None) -> str:
        """Dans cette version graphique, le mouvement provient du clic utilisateur."""
        return selected_move



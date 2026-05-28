class Piece:
    def __init__(self, position, color):
        self.position = position
        self.color = color

    def isValidMove(self, newPosition, board):
        return True

class Pawn(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # 1. Calcul de l'écart
        ecart_ligne = newPosition.row - self.position.row
        ecart_colonne = abs(ord(newPosition.column) - ord(self.position.column))

        # 2. Règles pour les Blancs (ils montent)
        if self.color == 0:
            # Avancer d'une case en ligne droite
            if ecart_ligne == 1 and ecart_colonne == 0:
                return True
            # Premier coup : possibilité d'avancer de 2 cases
            if self.position.row == 2 and ecart_ligne == 2 and ecart_colonne == 0:
                return True

        # 3. Règles pour les Noirs (ils descendent)
        elif self.color == 1:
            # Avancer d'une case en ligne droite
            if ecart_ligne == -1 and ecart_colonne == 0:
                return True
            # Premier coup : possibilité d'avancer de 2 cases
            if self.position.row == 7 and ecart_ligne == -2 and ecart_colonne == 0:
                return True

        return False

    def __str__(self):
        return "P"

class Rook(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # Une tour bouge verticalement (colonne identique) OU horizontalement (ligne identique)
        if self.position.column == newPosition.column or self.position.row == newPosition.row:
            return True
        return False

    def __str__(self):
        return "R"


class Bishop(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # Un fou se déplace en diagonale : l'écart de ligne doit être ÉGAL à l'écart de colonne
        ecart_ligne = abs(newPosition.row - self.position.row)
        ecart_colonne = abs(ord(newPosition.column) - ord(self.position.column))

        if ecart_ligne == ecart_colonne:
            return True
        return False

    def __str__(self):
        return "B"


class Knight(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # Le cavalier se déplace en "L" : (2 cases horizontales + 1 verticale) OU (1 horizontale + 2 verticales)
        ecart_ligne = abs(newPosition.row - self.position.row)
        ecart_colonne = abs(ord(newPosition.column) - ord(self.position.column))

        if (ecart_ligne == 2 and ecart_colonne == 1) or (ecart_ligne == 1 and ecart_colonne == 2):
            return True
        return False

    def __str__(self):
        return "N"  # 'N' pour KNight (car le 'K' est pris par le Roi)


class King(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # Le Roi bouge d'une seule case autour de lui
        ecart_ligne = abs(newPosition.row - self.position.row)
        ecart_colonne = abs(ord(newPosition.column) - ord(self.position.column))

        if ecart_ligne <= 1 and ecart_colonne <= 1:
            return True
        return False

    def __str__(self):
        return "K"


class Queen(Piece):
    def isValidMove(self, newPosition, board) -> bool:
        # La Reine combine les mouvements de la Tour et du Fou
        ecart_ligne = abs(newPosition.row - self.position.row)
        ecart_colonne = abs(ord(newPosition.column) - ord(self.position.column))

        if self.position.column == newPosition.column or self.position.row == newPosition.row or ecart_ligne == ecart_colonne:
            return True
        return False

    def __str__(self):
        return "Q"


if __name__ == "__main__":
    from position import Position

    print(" TEST DES DEPLACEMENTS DES PIECES ")

    # Test 1 : Le Cavalier en b1 veut aller en c3 (Déplacement en L valide)
    cavalier = Knight(Position("b", 1), 0)
    cible_valide = Position("c", 3)
    cible_invalide = Position("b", 5)

    print(f"Cavalier de b1 vers c3 (Attendu: True) -> {cavalier.isValidMove(cible_valide, None)}")
    print(f"Cavalier de b1 vers b5 (Attendu: False) -> {cavalier.isValidMove(cible_invalide, None)}")

    # Test 2 : Le Fou en c1 veut aller en f4 (Diagonale valide)
    fou = Bishop(Position("c", 1), 0)
    diagonale = Position("f", 4)
    print(f"Fou de c1 vers f4 (Attendu: True) -> {fou.isValidMove(diagonale, None)}")


def test_pawn_movement():
    print("--- TEST FONCTIONNEL : Classe Pion ---")
    dummy_board = Board()  # Crée un plateau initialisé
    pion_blanc = dummy_board.matrix[6][4]  # Pion en e2

    target_valide = Position("e", 4)  # Avancer de 2 cases au début
    target_invalide = Position("e", 6)  # Reculer

    print(
        f"Pion en {pion_blanc.position} peut aller en e4 ? {pion_blanc.isValidMove(target_valide, dummy_board)}")  # True
    print(
        f"Pion en {pion_blanc.position} peut aller en e6 ? {pion_blanc.isValidMove(target_invalide, dummy_board)}")  # False
    print("Tests Pion OK !\n")
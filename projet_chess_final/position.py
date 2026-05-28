class Position:
    """Représente une position sur l'échiquier (colonne 'a'-'h', ligne 1-8)."""
    def __init__(self, column: str, row: int):
        self.column = column  # ex: 'e'
        self.row = row        # ex: 1

    def __str__(self):
        return f"{self.column}{self.row}"

    def to_matrix_indices(self):
        """Convertit la position d'échecs (e1) en indices de matrice (ligne, col)."""
        col_idx = ord(self.column) - ord('a')
        row_idx = 8 - self.row
        return row_idx, col_idx

    @staticmethod
    def from_matrix_indices(row_idx, col_idx):
        """Crée une Position à partir d'indices de matrice."""
        column = chr(col_idx + ord('a'))
        row = 8 - row_idx
        return Position(column, row)

# --- TEST FONCTIONNEL DU MODULE ---
if __name__ == "__main__":
    print("--- TEST : Classe Position ---")
    p = Position("e", 4)
    print(f"Position : {p}")

def test_position():
    print("--- TEST FONCTIONNEL : Classe Position ---")
    p1 = Position("e", 4)
    print(f"Position créée : {p1}")  # Attendu : e4
    r, c = p1.to_matrix_indices()
    print(f"Indices de matrice pour e4 : Ligne {r}, Colonne {c}") # Attendu : Ligne 4, Col 4
    print("Tests Position OK !\n")
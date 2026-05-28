# ==============================================================================
# FICHIER : chess.py (Version Spéciale Mac - Plateau Canvas)
# ==============================================================================
import tkinter as tk
from tkinter import messagebox
import json
import os

# IMPORTATION DES MODULES
from position import Position
from board import Board
from player import Player
from ai_player import AIPlayer
from pieces import King, Queen, Rook, Bishop, Knight, Pawn


class Chess:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Project 2026")

        self.board = Board()
        self.selected_tile = None

        # Taille d'une case en pixels
        self.square_size = 60

        self.piece_images = {}
        self.load_images()

        self.initPlayers()
        self.create_widgets()
        self.displayBoard()

    def load_images(self):
        """Charge les images."""
        try:
            raw_images = {
                ('P', 0): tk.PhotoImage(file="images/white_pawn.png"),
                ('R', 0): tk.PhotoImage(file="images/white_rook.png"),
                ('N', 0): tk.PhotoImage(file="images/white_knight.png"),
                ('B', 0): tk.PhotoImage(file="images/white_bishop.png"),
                ('Q', 0): tk.PhotoImage(file="images/white_queen.png"),
                ('K', 0): tk.PhotoImage(file="images/white_king.png"),

                ('P', 1): tk.PhotoImage(file="images/black_pawn.png"),
                ('R', 1): tk.PhotoImage(file="images/black_rook.png"),
                ('N', 1): tk.PhotoImage(file="images/black_knight.png"),
                ('B', 1): tk.PhotoImage(file="images/black_bishop.png"),
                ('Q', 1): tk.PhotoImage(file="images/black_queen.png"),
                ('K', 1): tk.PhotoImage(file="images/black_king.png"),
            }

            # REDIMENSIONNEMENT AUTOMATIQUE
            # On adapte l'échelle selon la taille de vos images pour qu'elles rentrent dans 60 pixels
            for key, img in raw_images.items():
                # On regarde la largeur de votre image d'origine
                width = img.width()

                # On calcule le facteur de division nécessaire (ex: si 240px, 240 // 60 = 4)
                factor = max(1, width // self.square_size)

                # On applique la réduction de taille et on stocke l'image finale
                self.piece_images[key] = img.subsample(factor, factor)

            print("Liaison et redimensionnement des images réussis !")

        except tk.TclError as e:
            print("Erreur lors du chargement ou du redimensionnement des images :", e)

    def initPlayers(self):
        self.players = [Player("Joueur 1", 0), AIPlayer("AI", 1)]
        self.currentPlayer = self.players[0]

    def create_widgets(self):
        """Crée une zone de dessin (Canvas) pour éviter les bugs de boutons sur Mac."""
        # Un échiquier fait 8 cases * 60 pixels = 480 pixels
        self.canvas = tk.Canvas(self.root, width=480, height=480, bg="white")
        self.canvas.pack(side=tk.TOP, padx=10, pady=10)

        # On capte le clic de souris directement sur le plateau
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.status_label = tk.Label(self.root, text="À vous de jouer (Blancs)", font=("Arial", 14))
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X, pady=5)

        control_frame = tk.Frame(self.root)
        control_frame.pack(side=tk.BOTTOM, fill=tk.X)
        tk.Button(control_frame, text="Sauvegarder", command=self.saveGame).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(control_frame, text="Nouvelle Partie", command=self.resetGame).pack(side=tk.LEFT, padx=5, pady=5, expand=True)
        tk.Button(control_frame, text="Charger", command=self.loadGame).pack(side=tk.RIGHT, padx=5, pady=5)

    def resetGame(self):
        """Réinitialise complètement le jeu pour démarrer une nouvelle partie."""
        # 1. On recrée un plateau tout neuf (remet les pièces à leur place d'origine)
        self.board = Board()
        self.selected_tile = None

        # 2. On remet les joueurs à zéro et on redonne le tour aux Blancs
        self.initPlayers()
        self.currentPlayer = self.players[0]

        # 3. On réactive le clic de souris au cas où il avait été bloqué
        self.canvas.unbind("<Button-1>")
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        # 4. On remet à jour le texte et l'affichage du plateau
        self.status_label.config(text="À vous de jouer (Blancs)")
        self.displayBoard()
        print("🔄 Nouvelle partie lancée !")

    def displayBoard(self):
        """Redessine le plateau et les pièces proprement."""
        self.canvas.delete("all")  # On efface tout pour reconstruire

        for r in range(8):
            for c in range(8):
                # 1. Dessin de la case de l'échiquier
                x1 = c * self.square_size
                y1 = r * self.square_size
                x2 = x1 + self.square_size
                y2 = y1 + self.square_size

                # Sélection de la couleur ou surbrillance verte si la case est sélectionnée
                if self.selected_tile and self.selected_tile.to_matrix_indices() == (r, c):
                    color = "#7b9734"  # Vert de sélection
                else:
                    color = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

                # 2. Dessin de la pièce s'il y en a une
                piece = self.board.matrix[r][c]
                if piece:
                    img = self.piece_images.get((str(piece), piece.color))
                    if img:
                        # On place l'image pile au centre de la case
                        self.canvas.create_image(x1 + 30, y1 + 30, image=img)

    def on_canvas_click(self, event):
        """Calcule la case cliquée en fonction des coordonnées X et Y de la souris."""
        if isinstance(self.currentPlayer, AIPlayer):
            return

        # Récupération brute des coordonnées du clic
        x = event.x
        y = event.y

        # On convertit les pixels en indices de matrice (0 à 7)
        col = event.x // self.square_size
        row = event.y // self.square_size

        if not (0 <= row < 8 and 0 <= col < 8):
            return

        pos_clicked = Position.from_matrix_indices(row, col)

        if self.selected_tile is None:
            piece = self.board.getPiece(pos_clicked)
            if piece and piece.color == self.currentPlayer.color:
                self.selected_tile = pos_clicked
                self.displayBoard()
        else:

            # Cas particulier : Si on reclique sur la MÊME case, on annule simplement la sélection
            if self.selected_tile == pos_clicked:
                self.selected_tile = None
                self.displayBoard()
                return

            # Si on clique sur une autre de ses propres pièces, on change de sélection directement
            next_piece = self.board.getPiece(pos_clicked)
            if next_piece and next_piece.color == self.currentPlayer.color:
                self.selected_tile = pos_clicked
                self.displayBoard()
                return

            move_candidate = f"{self.selected_tile} {pos_clicked}"
            if self.isValidMove(move_candidate):
                self.updateBoard(move_candidate)
                self.selected_tile = None
                self.switchPlayer()
            else:
                self.selected_tile = None
                self.displayBoard()
                messagebox.showwarning("Coup Invalide", "Ce déplacement n'est pas autorisé.")

    def isValidMove(self, move_str: str) -> bool:
        try:
            parts = move_str.split()
            if len(parts) != 2: return False
            start_pos = Position(parts[0][0], int(parts[0][1]))
            end_pos = Position(parts[1][0], int(parts[1][1]))
            piece = self.board.getPiece(start_pos)
            if piece is None or piece.color != self.currentPlayer.color:
                return False
            target_piece = self.board.getPiece(end_pos)
            if target_piece is not None and target_piece.color == piece.color:
                return False  # Interdit de manger ses propres pièces !
            return piece.isValidMove(end_pos, self.board)

        except Exception:
            return False

    def updateBoard(self, move_str: str):
        parts = move_str.split()
        start_pos = Position(parts[0][0], int(parts[0][1]))
        end_pos = Position(parts[1][0], int(parts[1][1]))
        r1, c1 = start_pos.to_matrix_indices()
        r2, c2 = end_pos.to_matrix_indices()

        # On regarde quelle pièce est sur la case d'arrivée avant le déplacement
        target_piece = self.board.matrix[r2][c2]

        # Déplacement de la pièce
        piece = self.board.matrix[r1][c1]
        self.board.matrix[r2][c2] = piece
        self.board.matrix[r1][c1] = None
        piece.position = end_pos

        # On redessine le plateau
        self.displayBoard()

        # 👑 LA SÉCURITÉ "FIN DE PARTIE" :
        # Si la pièce capturée était un Roi ('K'), le jeu s'arrête !
        if target_piece is not None and str(target_piece) == 'K':
            if target_piece.color == 0:
                winner = "L'IA (Noirs)"
            else:
                winner = "Vous (Blancs)"

            messagebox.showinfo("Fin de partie", f"Le Roi a été capturé ! Victoire de {winner} !")
            self.resetGame()
            return

    def switchPlayer(self):
        self.currentPlayer = self.players[1] if self.currentPlayer == self.players[0] else self.players[0]
        if self.currentPlayer.color == 0:
            self.status_label.config(text="Au tour des Blancs")
        else:
            self.status_label.config(text="L'IA réfléchit...")
            self.root.update()
            self.root.after(600, self.playAI)

    def playAI(self):
        ai_move = self.currentPlayer.askMove(self.board)
        if ai_move and self.isValidMove(ai_move):
            self.updateBoard(ai_move)
            self.switchPlayer()
        else:
            messagebox.showinfo("Fin de partie", "L'IA n'a plus de mouvements possibles.")

    def saveGame(self):
        game_state = {"current_player_color": self.currentPlayer.color, "board": []}
        for r in range(8):
            for c in range(8):
                piece = self.board.matrix[r][c]
                if piece:
                    game_state["board"].append({"type": str(piece), "color": piece.color, "row": r, "col": c})
        with open("savegame.json", "w") as f:
            json.dump(game_state, f)
        messagebox.showinfo("Sauvegarde", "La partie a été sauvegardée avec succès !")

    def loadGame(self):
        try:
            with open("savegame.json", "r") as f:
                game_state = json.load(f)
            self.board.matrix = [[None for _ in range(8)] for _ in range(8)]
            classes_dict = {'K': King, 'Q': Queen, 'R': Rook, 'B': Bishop, 'N': Knight, 'P': Pawn}
            for p_data in game_state["board"]:
                pos = Position.from_matrix_indices(p_data["row"], p_data["col"])
                piece_class = classes_dict[p_data["type"]]
                self.board.matrix[p_data["row"]][p_data["col"]] = piece_class(pos, p_data["color"])
            color = game_state["current_player_color"]
            self.currentPlayer = self.players[0] if self.players[0].color == color else self.players[1]
            self.displayBoard()
            messagebox.showinfo("Chargement", "Partie restaurée avec succès !")
        except FileNotFoundError:
            messagebox.showerror("Erreur", "Aucun fichier de sauvegarde trouvé.")


if __name__ == "__main__":
    root = tk.Tk()
    game = Chess(root)
    root.mainloop()

    # ==============================================================================
    # CRITÈRE : SAUVEGARDE ET RESTAURATION DANS UN FICHIER
    # ==============================================================================
    def saveGame(self):
        """Sauvegarde l'état du plateau et le joueur actuel dans un fichier JSON."""
        game_state = {
            "current_player_color": self.currentPlayer.color,
            "board": []
        }
        for r in range(8):
            for c in range(8):
                piece = self.board.matrix[r][c]
                if piece:
                    game_state["board"].append({
                        "type": str(piece),
                        "color": piece.color,
                        "row": r,
                        "col": c
                    })

        with open("savegame.json", "w") as f:
            json.dump(game_state, f)
        messagebox.showinfo("Sauvegarde", "La partie a été sauvegardée avec succès !")


    def loadGame(self):
        """Restaure une partie enregistrée à partir du fichier JSON."""
        try:
            with open("savegame.json", "r") as f:
                game_state = json.load(f)

            # Nettoyage du plateau actuel
            self.board.matrix = [[None for _ in range(8)] for _ in range(8)]

            # Reconstitution des pièces dynamiquement
            classes_dict = {'K': King, 'Q': Queen, 'R': Rook, 'B': Bishop, 'N': Knight, 'P': Pawn}
            for p_data in game_state["board"]:
                pos = Position.from_matrix_indices(p_data["row"], p_data["col"])
                piece_class = classes_dict[p_data["type"]]
                self.board.matrix[p_data["row"]][p_data["col"]] = piece_class(pos, p_data["color"])

            # Restauration du joueur courant
            color = game_state["current_player_color"]
            self.currentPlayer = self.players[0] if self.players[0].color == color else self.players[1]

            self.displayBoard()
            messagebox.showinfo("Chargement", "Partie restaurée avec succès !")
        except FileNotFoundError:
            messagebox.showerror("Erreur", "Aucun fichier de sauvegarde trouvé.")

if __name__ == "__main__":
    root = tk.Tk()
    game = Chess(root)
    root.mainloop()


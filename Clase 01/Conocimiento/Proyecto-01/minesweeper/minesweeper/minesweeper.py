import itertools
import random


class Minesweeper():
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):

        # Set initial width, height, and number of mines
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty field with no mines
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Add mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        # At first, player has found no mines
        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
        of where mines are located.
        """
        for i in range(self.height):
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")
            print("|")
        print("--" * self.width + "-")

    def is_mine(self, cell):
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """
        Returns the number of mines that are
        within one row and column of a given cell,
        not including the cell itself.
        """

        # Keep count of nearby mines
        count = 0

        # Loop over all cells within one row and column
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                # Ignore the cell itself
                if (i, j) == cell:
                    continue

                # Update count if cell in bounds and is mine
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """
        Checks if all mines have been flagged.
        """
        return self.mines_found == self.mines


class Sentence():
    """
    Logical statement about a Minesweeper game
    A sentence consists of a set of board cells,
    and a count of the number of those cells which are mines.
    """

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """
        Returns the set of all cells in self.cells known to be mines.
        """
        return self.cells if len(self.cells) == self.count else set()

    def known_safes(self):
        """
        Returns the set of all cells in self.cells known to be safe.
        """
        return self.cells if self.count == 0 else set()
        

    def mark_mine(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be a mine.
        """
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1

        

    def mark_safe(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be safe.
        """
        if cell in self.cells:
            self.cells.remove(cell)
        


class MinesweeperAI():
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):

        # Set initial height and width
        self.height = height
        self.width = width

        # Keep track of which cells have been clicked on
        self.moves_made = set()

        # Keep track of cells known to be safe or mines
        self.mines = set()
        self.safes = set()

        # List of sentences about the game known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        """
        Marks a cell as a mine, and updates all knowledge
        to mark that cell as a mine as well.
        """
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """
        Marks a cell as safe, and updates all knowledge
        to mark that cell as safe as well.
        """
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        vecinos = set()

        # 1) Registrar movimiento
        self.moves_made.add(cell)

        # 2) Marcar celda como segura
        self.mark_safe(cell)

        # 3) Buscar vecinos
        for fila in range(cell.row - 1, cell.row + 2):
            for col in range(cell.col - 1, cell.col + 2):

                # No agregar la misma celda
                if (fila, col) != cell:

                    # Verificar que esté dentro del tablero
                    if 0 <= fila < self.height and 0 <= col < self.width:
                        vecinos.add((fila, col))

        # Crear nueva Sentence evitando duplicados
        nueva_sentence = Sentence(vecinos, count)

        existe = False
        for sentence in self.knowledge:
            if sentence.cells == nueva_sentence.cells and sentence.count == nueva_sentence.count:
                existe = True

        if not existe:
            self.knowledge.append(nueva_sentence)

        # 4) Marcar minas y seguras conocidas
        for sentence in self.knowledge:
            for mine in sentence.known_mines():
                self.mark_mine(mine)

            for safe in sentence.known_safes():
                self.mark_safe(safe)

        # 5) Inferencia
        nuevas_sentencias = []

        for sentence1 in self.knowledge:
            for sentence2 in self.knowledge:

                if sentence1.cells < sentence2.cells:
                    new_cells = sentence2.cells - sentence1.cells
                    new_count = sentence2.count - sentence1.count

                    nueva = Sentence(new_cells, new_count)

                    existe = False
                    for sentence in self.knowledge:
                        if sentence.cells == nueva.cells and sentence.count == nueva.count:
                            existe = True

                    for sentence in nuevas_sentencias:
                        if sentence.cells == nueva.cells and sentence.count == nueva.count:
                            existe = True

                    if not existe:
                        nuevas_sentencias.append(nueva)

        # Agregar conocimiento nuevo
        for sentence in nuevas_sentencias:
            self.knowledge.append(sentence)

        # Volver a revisar si las nuevas reglas permiten descubrir algo
        for sentence in self.knowledge:
            for mine in sentence.known_mines():
                self.mark_mine(mine)

            for safe in sentence.known_safes():
                self.mark_safe(safe)
    def make_safe_move(self):
        """
        Returns a safe cell to choose on the Minesweeper board.
        The move must be known to be safe, and not already a move
        that has been made.

        This function may use the knowledge in self.mines, self.safes
        and self.moves_made, but should not modify any of those values.
        """
        raise NotImplementedError

    def make_random_move(self):
        """
        Returns a move to make on the Minesweeper board.
        Should choose randomly among cells that:
            1) have not already been chosen, and
            2) are not known to be mines
        """
        raise NotImplementedError

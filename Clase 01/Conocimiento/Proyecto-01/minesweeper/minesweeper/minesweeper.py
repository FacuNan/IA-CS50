import itertools
import random


class Minesweeper():
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):

        self.height = height
        self.width = width
        self.mines = set()

        self.board = []

        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)

            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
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
        Returns number of mines nearby
        """

        count = 0

        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                if (i, j) == cell:
                    continue

                if 0 <= i < self.height and 0 <= j < self.width:

                    if self.board[i][j]:
                        count += 1

        return count


    def won(self):
        return self.mines_found == self.mines



class Sentence():
    """
    Logical statement about a Minesweeper game
    """

    def __init__(self, cells, count):

        self.cells = set(cells)
        self.count = count


    def __eq__(self, other):

        return (
            self.cells == other.cells
            and self.count == other.count
        )


    def __str__(self):

        return f"{self.cells} = {self.count}"


    def known_mines(self):
        """
        Returns cells known to be mines
        """

        if len(self.cells) == self.count:
            return self.cells

        return set()


    def known_safes(self):
        """
        Returns cells known to be safe
        """

        if self.count == 0:
            return self.cells

        return set()


    def mark_mine(self, cell):

        if cell in self.cells:

            self.cells.remove(cell)
            self.count -= 1


    def mark_safe(self, cell):

        if cell in self.cells:

            self.cells.remove(cell)

class MinesweeperAI():
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):

        self.height = height
        self.width = width

        self.moves_made = set()

        self.mines = set()
        self.safes = set()

        self.knowledge = []


    def mark_mine(self, cell):
        """
        Marks a cell as a mine
        """

        self.mines.add(cell)

        for sentence in self.knowledge:
            sentence.mark_mine(cell)


    def mark_safe(self, cell):
        """
        Marks a cell as safe
        """

        self.safes.add(cell)

        for sentence in self.knowledge:
            sentence.mark_safe(cell)



    def add_knowledge(self, cell, count):
        """
        Adds new knowledge to the AI
        """

        vecinos = set()

        # 1) Registrar movimiento
        self.moves_made.add(cell)

        # 2) Marcar celda como segura
        self.mark_safe(cell)

        fila_actual = cell[0]
        col_actual = cell[1]


        # 3) Crear nueva sentencia
        for fila in range(fila_actual - 1, fila_actual + 2):

            for col in range(col_actual - 1, col_actual + 2):

                if 0 <= fila < self.height and 0 <= col < self.width:

                    if (fila, col) != cell:

                        if (fila, col) in self.mines:

                            count -= 1

                        elif (fila, col) in self.safes:

                            pass

                        else:

                            vecinos.add((fila, col))


        nueva_sentence = Sentence(vecinos, count)


        if nueva_sentence not in self.knowledge:

            self.knowledge.append(nueva_sentence)



        # 4) Marcar minas y seguros conocidos

        for sentence in self.knowledge:

            for mine in set(sentence.known_mines()):

                self.mark_mine(mine)


            for safe in set(sentence.known_safes()):

                self.mark_safe(safe)



        # 5) Inferencia de nuevas sentencias

        nuevas_sentencias = []


        for sentence1 in self.knowledge:

            for sentence2 in self.knowledge:


                if sentence1.cells < sentence2.cells:


                    nuevas_celdas = sentence2.cells - sentence1.cells

                    nuevo_count = sentence2.count - sentence1.count


                    nueva = Sentence(nuevas_celdas, nuevo_count)


                    if nueva not in self.knowledge and nueva not in nuevas_sentencias:

                        nuevas_sentencias.append(nueva)



        for sentence in nuevas_sentencias:

            self.knowledge.append(sentence)



        # Revisar nuevas conclusiones

        for sentence in self.knowledge:

            for mine in set(sentence.known_mines()):

                self.mark_mine(mine)


            for safe in set(sentence.known_safes()):

                self.mark_safe(safe)




    def make_safe_move(self):
        """
        Returns a safe cell not already chosen
        """

        for cell in self.safes:

            if cell not in self.moves_made:

                return cell


        return None




    def make_random_move(self):
        """
        Returns random valid move
        """

        posibles_movimientos = []


        for fila in range(self.height):

            for col in range(self.width):

                if ((fila, col) not in self.moves_made
                    and (fila, col) not in self.mines):

                    posibles_movimientos.append((fila, col))


        if not posibles_movimientos:

            return None


        return random.choice(posibles_movimientos)
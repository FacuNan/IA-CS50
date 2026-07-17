import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    count_x = sum(casilla == X for fila in board for casilla in fila)
    count_o = sum(casilla == O for fila in board for casilla in fila)

    if count_x == count_o:
        return X
    return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    return {
        (i, j)
        for i, fila in enumerate(board)
        for j, casilla in enumerate(fila)
        if casilla == EMPTY
    }


def result(board, accion):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    fila, columna = accion

    # Validar coordenadas
    if fila < 0 or fila > 2 or columna < 0 or columna > 2:
        raise Exception("Movimiento fuera de rango")

    # Validar casilla ocupada
    if board[fila][columna] != EMPTY:
        raise Exception("Casilla ocupada")

    tablero_nuevo = [fila.copy() for fila in board]

    tablero_nuevo[fila][columna] = player(board)

    return tablero_nuevo


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """

    lineas_ganadoras = []

    for i in range(3):
        lineas_ganadoras.append([(i,0), (i,1), (i,2)])

    for j in range(3):
        lineas_ganadoras.append([(0,j), (1,j), (2,j)])

    lineas_ganadoras.append([(0,0), (1,1), (2,2)])
    lineas_ganadoras.append([(0,2), (1,1), (2,0)])

    for linea in lineas_ganadoras:
        valores = []

        for fila, columna in linea:
            valores.append(board[fila][columna])

        if valores[0] == valores[1] == valores[2] and valores[0] != EMPTY:
            return valores[0]

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    return winner(board) is not None or len(actions(board)) == 0


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    ganador = winner(board)

    if ganador == X:
        return 1
    elif ganador == O:
        return -1

    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board):
        return None

    jugador = player(board)

    if jugador == X:
        mejor_valor = -math.inf
        mejor_accion = None

        for accion in actions(board):
            valor = min_value(result(board, accion))

            if valor > mejor_valor:
                mejor_valor = valor
                mejor_accion = accion

        return mejor_accion

    else:
        mejor_valor = math.inf
        mejor_accion = None

        for accion in actions(board):
            valor = max_value(result(board, accion))

            if valor < mejor_valor:
                mejor_valor = valor
                mejor_accion = accion

        return mejor_accion


def max_value(board):
    if terminal(board):
        return utility(board)

    valor = -math.inf

    for accion in actions(board):
        valor = max(valor, min_value(result(board, accion)))

    return valor


def min_value(board):
    if terminal(board):
        return utility(board)

    valor = math.inf

    for accion in actions(board):
        valor = min(valor, max_value(result(board, accion)))

    return valor


       





board = [" "]*9

def display_board():
    print(board[0] + "|" + board[1] + "|" + board[2])
    print("-+-+-+")
    print(board[3] + "|" + board[4] + "|" + board[5])
    print("-+-+-+")
    print(board[6] + "|" + board[7] + "|" + board[8])
    print("-+-+-+")

def get_winner():
    winning_combinations = [(0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6) ]
        
    for combo in winning_combinations:
        a,b,c, = combo

        if board[a]==board[b]==board[c] and board[a]!=" ":
            return board[a]
            
    return None

def check_draw():
    return " " not in board

def minimax(is_maximizing):

    winner = get_winner()

    if winner == "O":
        return +1
    if winner == "X":
        return -1
    if check_draw():
        return 0
        
    if is_maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i]== " ":
                board[i] = "O"
                score = minimax(False)
                board[i]= " "

                if score > best_score:
                    best_score = score
        return best_score
        
    else:
        best_score = float("inf")

        for i in range(9):
            if board[i]== " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "

                if score < best_score:
                    best_score = score
        return best_score
        

def best_move():
    best_score = float("-inf")
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i]=" "

            if score > best_score:
                best_score = score
                move = i 
    return move

while True:

    display_board()

    position = int(input("choose position(1-9): ")) - 1

    if position < 0 or position > 8:
        print("Invalid position")
        continue
        
    if board[position]!= " ":
        print("position occupied")
        continue
        
    board[position] = "X"

    winner = get_winner()

    if winner == "X":
        display_board()
        print("You win!")
        break

    if check_draw():
        display_board()
        print("Match draw")
        break

    move = best_move()
    board[move] = "O"

    winner = get_winner()

    if winner == "O":
        display_board()
        print("AI Wins")
        break

    if check_draw():
        display_board()
        print("Match draw")
        break
        
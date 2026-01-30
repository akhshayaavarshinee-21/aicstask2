tictactoe_board= [' ' for _ in range(9)]
def print_tictactoe_board():
    print()
    for i in range (3):
        print('|' + '|'.join(tictactoe_board[i*3:(i+1)*3])+'|')
    print()

def checkwinner(player):
    w_combinations = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in w_combinations:
        if all (tictactoe_board[i]== player for i in combo):
            return True
    return False
def isdraw():
    return ' ' not in tictactoe_board

def minimax(ismaximizing):
    if checkwinner('O'):
        return 1
    if checkwinner('X'):
        return -1
    if isdraw():
        return 0

    if ismaximizing:
        bscore=-100
        for i in range (9):
            if tictactoe_board[i] == ' ':
                tictactoe_board[i] = 'O'
                score = minimax(False)
                tictactoe_board[i] =' '
                bscore = max ( bscore ,score)
        return bscore
    else:
        bscore = 100
        for i in range (9):
            if tictactoe_board[i] == ' ':
                tictactoe_board[i]='X'
                score = minimax(True)
                tictactoe_board[i]=' '
                bscore = min(bscore, score)
        return bscore

def move_of_ai():
    bscore= -100
    bmove = 0
    for i in range(9):
        if tictactoe_board [i] == ' ':
            tictactoe_board[i] = 'O'
            score = minimax(False)
            tictactoe_board[i] =' '
            if score> bscore:
                bscore = score
                bmove =i
    tictactoe_board[bmove]='O'

def move_of_human():
    while True:
        move=int(input("enter your move (1-9):"))-1
        if 0 <= move <= 8 and tictactoe_board [move]==' ':
                tictactoe_board[move]='X'
                break
        else:
                print("Invalid move.try again! Enter a move from(1-9) :")

def playgame_tictactoe():
    print(" Welcome to TIC-TAC-TOE")
    print(" You: X | AI: O ")
    print(" The moves / positions will be from : 1 to 9 ")
    print_tictactoe_board()

    while True:
        move_of_human()
        print_tictactoe_board()
        if checkwinner('X'):
            print("You win!")
            break
        if isdraw():
            print(" It is a draw match")
            break
        print("AI is making a move...")
        move_of_ai()
        print_tictactoe_board()
        if checkwinner('O'):
            print("AI wins!")
            break

playgame_tictactoe()
            
            
                

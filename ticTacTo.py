import numpy as np

board = np.zeros([3,3],dtype=int)

def print_board(b):
    symbols = {0:" ",1:"X",-1:"O"}
    
    for r in range(3):
        row = " | ".join(symbols[val] for val in b[r])
        print(" "+row)
        
        if r < 2 :
            print("---+---+---")
    print()
    
    
def check_winner(b):
    if 3 in np.sum(b,axis=1) or 3 in np.sum(b,axis=0):
        return "X"
    
    if -3 in np.sum(b,axis=1) or -3 in np.sum(b,axis=0):
        return "O" 
    
    if np.trace(b) == 3  or np.trace(np.fliplr(b)) == 3 :
        return "X"
    
    if np.trace(b) == -3  or np.trace(np.fliplr(b)) == -3 :
            return "O"
    
    if not 0 in b :
        return "DRAW"
    
    return None  

current = 1

print("Welcome to Tic Tac Toe")
      
print_board(board)            


while True :
    if current ==1 :
        player = "X"
    else:
        player = "O"
    
    
    
    try :
        row = int(input(player +"- Enter row (0,1,2): "))
        col = int(input(player +"- Enter column (0,1,2): "))  
        
    except ValueError:
        print("please enter numbers only \n")
        continue
    
    
    if row < 0 or row > 2 or col < 0 or col > 2:
        print("row and column must be between 0 and 2")
        continue                      # ✅ FIX 1: Added continue
                                      #    Before: message printed but code kept running
                                      #    -> board[5,5] caused IndexError crash
                                      #    -> board[-1,-1] silently marked the wrong cell (NumPy negative indexing)
                                      #    Now: invalid range is rejected, no crash, turn is not wasted
    
    if board[row,col] != 0 :
        print("cell is already taken ")
        continue                      # ✅ FIX 2: Added continue
                                      #    Before: message printed but the next line
                                      #    board[row,col] = current overwrote the cell anyway
                                      #    -> user's X silently turned into O (silent bug!)
                                      #    Now: taken cell is rejected, no overwrite
    
    board[row,col] = current
    
    print_board(board)
    
    result = check_winner(board)
    
    if result is not None:
        if result == "DRAW":
            print("ohho its Draw")
        else:
            print(result,"Wins")
        
        break
    
    if current == 1 :
        current =-1
    else:
        current =1
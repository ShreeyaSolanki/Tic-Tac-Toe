import tkinter as tk
from tkinter import messagebox
board=[""]*9
current_player="X"
game_over=False
def check_winner():
    winning_lines=[
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in winning_lines:
        if board[a]==board[b]==board[c] !="":
            return board[a]
    return None
root=tk.Tk()
buttons=[]
for position in range(9):
    button=tk.Button(
        root,
        text="",
        command= lambda p=position: make_move(p)
    )
    button.grid(row=1+position//3,column=position%3)
    buttons.append(button)
status_label=tk.Label(
    root,
    text=("Player X's turn"),
    font=("Areal",16)
)
status_label.grid(row=0,column=0,columnspan=3,pady=10)
def make_move(position):
    global game_over,current_player
    if game_over or board[position] != "":
        return 
    board[position]=current_player
    buttons[position].config(text=current_player)
    winner=check_winner()
    if winner:
        status_label.config(text=f"Player {winner} wins")
        game_over=True
    elif "" not in board:
        status_label.config(text=f"It's a Tie!")
        game_over=True
    else:
        current_player="O" if current_player=="X" else "X"
        status_label.config(text=f"Player {current_player}'s turn")
def reset_game():
    global board, current_player, game_over
    board=[""]*9
    current_player="X"
    game_over=False
    for button in buttons:
        button.config(text="")
    status_label.config(text="Player X's turn")
root.title("Tic Tac Toe")
root.resizable=(False,False)
reset_button=tk.Button(root,
                       text="New Game",
                       font=("Areal",12),
                       command=reset_game
                       )
reset_button.grid(row=4,column=0,columnspan=3,pady=10)
root.mainloop()

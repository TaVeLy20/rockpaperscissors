from tkinter import *
import random

root = Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.config(bg="#E2A266")

lbl = Label(text = "Rock Paper Scissors Game",fg="#3A2818")

playerchoice = 0
aichoice = 0

def rockchosen():
    global playerchoice
    playerchoice = 1

def paperchosen():
    global playerchoice
    playerchoice = 2   

def scissorschosen():
    global playerchoice
    playerchoice = 3

def aichoose():
    global aichoice
    aichoice = random.randint(1,3)

def battle():   
    aichoose()

    if playerchoice == 1 and aichoice == 3:
        winner = "player"
    elif playerchoice == 2 and aichoice == 1:
        winner = "player"
    elif playerchoice == 3 and aichoice == 2:
        winner = "player"
    elif playerchoice == aichoice:
        winner = "draw"
    else:
        winner = "AI"

    if winner == "player":
        announcement = "YOU WON!"
    elif winner == "draw":
        announcement = "IT IS A DRAW!"
    elif winner == "AI":
        announcement = "YOU LOST"

    if aichoice == 1:
        dispai = "rock"
    elif aichoice == 2:
        dispai = "paper"
    elif aichoice == 3:
        dispai = "scissors"

    reason = "\nbecause the AI chose " + dispai

    textbox.insert(END, announcement+reason)

textbox = Text(bg="#521C18", fg="#DBDD60")

rockbutton = Button(text="Rock", command=rockchosen, bg="#373038", fg="#E9E8C5")
paperbutton = Button(text="Paper", command=paperchosen, bg="#DDD9B8", fg="#212783")
scissorbutton = Button(text="Scissors", command=scissorschosen, bg="#222961", fg="#D3D3D3")

fightbutton = Button(text="FIGHT", command=battle, bg="#000000", fg="#F53E3E")

lbl.place(x=120, y=20)
rockbutton.place(x=120, y=60)
paperbutton.place(x=160, y=60)
scissorbutton.place(x=205, y=60)
fightbutton.place(x=160, y=100)
textbox.place(x=0, y=140)

root.mainloop()
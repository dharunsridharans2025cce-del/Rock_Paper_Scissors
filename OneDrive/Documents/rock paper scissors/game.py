import tkinter as tk
import random

# --- Main Window ---
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.configure(bg="#1e1e2f")

# --- Variables ---
user_score = 0
computer_score = 0
game_over = False

# --- Functions ---
def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user, computer):
    global user_score, computer_score

    if user == computer:
        return "It's a tie!"

    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper"):
        user_score += 1
        return "You win this round!"
    else:
        computer_score += 1
        return "Computer wins this round!"

def update_score():
    score_label.config(text=f"You: {user_score} | Computer: {computer_score}")

def check_winner():
    global game_over
    if user_score == 2 or computer_score == 2:
        game_over = True
        if user_score == 2:
            result_label.config(text=result_label.cget("text") + "\n🏆 You won the game!")
        else:
            result_label.config(text=result_label.cget("text") + "\n💻 Computer won the game!")

def play(user_choice):
    global game_over
    if game_over:
        return

    computer_choice = get_computer_choice()
    result = determine_winner(user_choice, computer_choice)

    result_label.config(
        text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n\n{result}"
    )

    update_score()
    check_winner()

def reset_game():
    global user_score, computer_score, game_over
    user_score = 0
    computer_score = 0
    game_over = False
    result_label.config(text="")
    update_score()

def show_game():
    home_frame.pack_forget()
    game_frame.pack(fill="both", expand=True)
    reset_game()

def show_home():
    game_frame.pack_forget()
    home_frame.pack(fill="both", expand=True)

# --- Home Screen ---
home_frame = tk.Frame(root, bg="#1e1e2f")

title = tk.Label(home_frame, text="🎮 Rock Paper Scissors",
                 font=("Arial", 20), bg="#1e1e2f", fg="white")
title.pack(pady=40)

desc = tk.Label(home_frame, text="First to win 2 rounds wins!",
                bg="#1e1e2f", fg="white")
desc.pack(pady=10)

start_btn = tk.Button(home_frame, text="Start Game",
                      command=show_game, bg="#4CAF50", fg="white",
                      padx=20, pady=10)
start_btn.pack(pady=20)

home_frame.pack(fill="both", expand=True)

# --- Game Screen ---
game_frame = tk.Frame(root, bg="#1e1e2f")

game_title = tk.Label(game_frame, text="Choose Your Move",
                      font=("Arial", 18), bg="#1e1e2f", fg="white")
game_title.pack(pady=20)

btn_frame = tk.Frame(game_frame, bg="#1e1e2f")
btn_frame.pack()

tk.Button(btn_frame, text="🪨 Rock", width=10,
          command=lambda: play("rock")).grid(row=0, column=0, padx=5, pady=5)

tk.Button(btn_frame, text="📄 Paper", width=10,
          command=lambda: play("paper")).grid(row=0, column=1, padx=5, pady=5)

tk.Button(btn_frame, text="✂️ Scissors", width=10,
          command=lambda: play("scissors")).grid(row=0, column=2, padx=5, pady=5)

result_label = tk.Label(game_frame, text="", bg="#1e1e2f", fg="white")
result_label.pack(pady=20)

score_label = tk.Label(game_frame, text="You: 0 | Computer: 0",
                       bg="#1e1e2f", fg="white")
score_label.pack(pady=10)

btn_bottom = tk.Frame(game_frame, bg="#1e1e2f")
btn_bottom.pack(pady=20)

tk.Button(btn_bottom, text="🔄 Play Again",
          command=reset_game, bg="#ff9800", fg="white").grid(row=0, column=0, padx=10)

tk.Button(btn_bottom, text="🏠 Home",
          command=show_home, bg="#2196F3", fg="white").grid(row=0, column=1, padx=10)

# --- Run App ---
root.mainloop()
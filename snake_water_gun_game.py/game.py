import tkinter as tk
from tkinter import messagebox
import random

# Choices
choices = ["Snake", "Water", "Gun"]

# Scores
user_score = 0
comp_score = 0

def computer_choice():
    return random.choice(choices)

def decide_winner(user, comp):
    if user == comp:
        return "It's a Tie!"
    elif (user == "Snake" and comp == "Water") or \
         (user == "Water" and comp == "Gun") or \
         (user == "Gun" and comp == "Snake"):
        return "🎉 You Win!"
    else:
        return "💻 Computer Wins!"

def play(user_choice):
    global user_score, comp_score

    comp = computer_choice()
    result = decide_winner(user_choice, comp)

    # Update labels
    user_label.config(text=f"Your Choice: {user_choice}", fg="#00FF00")
    comp_label.config(text=f"Computer's Choice: {comp}", fg="#FF6347")
    result_label.config(text=result, fg="#FFD700")

    # Update score
    if "You Win" in result:
        user_score += 1
    elif "Computer Wins" in result:
        comp_score += 1
    score_label.config(text=f"🏆 Score: You {user_score} - {comp_score} Computer")

    # Flash animation
    result_label.after(200, lambda: result_label.config(fg="white"))
    result_label.after(400, lambda: result_label.config(fg="#FFD700"))

def reset_game():
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    score_label.config(text="🏆 Score: You 0 - 0 Computer")
    user_label.config(text="Your Choice: None")
    comp_label.config(text="Computer's Choice: None")
    result_label.config(text="Click a button to start!")

def quit_game():
    messagebox.showinfo("Goodbye!", "Thanks for playing Snake–Water–Gun 🎮")
    root.destroy()

# GUI Setup
root = tk.Tk()
root.title("Snake–Water–Gun Game 🎮")
root.geometry("500x400")
root.config(bg="#1E1E2E")

# Labels
title_label = tk.Label(root, text="🐍 Snake – 💧 Water – 🔫 Gun", 
                       font=("Comic Sans MS", 18, "bold"), bg="#1E1E2E", fg="#FFD700")
title_label.pack(pady=15)

user_label = tk.Label(root, text="Your Choice: None", font=("Arial", 12), bg="#1E1E2E", fg="white")
user_label.pack(pady=5)

comp_label = tk.Label(root, text="Computer's Choice: None", font=("Arial", 12), bg="#1E1E2E", fg="white")
comp_label.pack(pady=5)

result_label = tk.Label(root, text="Click a button to start!", font=("Arial", 14, "bold"),
                        bg="#1E1E2E", fg="#FFD700")
result_label.pack(pady=10)

score_label = tk.Label(root, text="🏆 Score: You 0 - 0 Computer", font=("Arial", 12, "bold"),
                       bg="#1E1E2E", fg="white")
score_label.pack(pady=10)

# Buttons
button_frame = tk.Frame(root, bg="#1E1E2E")
button_frame.pack(pady=20)

snake_btn = tk.Button(button_frame, text="🐍 Snake", font=("Arial", 14, "bold"), width=10,
                      bg="#2ECC71", fg="white", command=lambda: play("Snake"))
snake_btn.grid(row=0, column=0, padx=10)

water_btn = tk.Button(button_frame, text="💧 Water", font=("Arial", 14, "bold"), width=10,
                      bg="#3498DB", fg="white", command=lambda: play("Water"))
water_btn.grid(row=0, column=1, padx=10)

gun_btn = tk.Button(button_frame, text="🔫 Gun", font=("Arial", 14, "bold"), width=10,
                    bg="#E74C3C", fg="white", command=lambda: play("Gun"))
gun_btn.grid(row=0, column=2, padx=10)

# Control buttons
control_frame = tk.Frame(root, bg="#1E1E2E")
control_frame.pack(pady=15)

reset_btn = tk.Button(control_frame, text="🔄 Reset", font=("Arial", 12, "bold"),
                      bg="#F39C12", fg="white", command=reset_game)
reset_btn.grid(row=0, column=0, padx=10)

quit_btn = tk.Button(control_frame, text="❌ Quit", font=("Arial", 12, "bold"),
                     bg="#8E44AD", fg="white", command=quit_game)
quit_btn.grid(row=0, column=1, padx=10)

root.mainloop()

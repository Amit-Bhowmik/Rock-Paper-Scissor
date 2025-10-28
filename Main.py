import tkinter as tk
from tkinter import messagebox
import random

CHOICES = ["Rock", "Paper", "Scissors"]

class RPSGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.geometry("560x320")
        self.minsize(420, 260)
        self.resizable(True, True)

     
        for i in (0, 2):
            self.columnconfigure(i, weight=1)
            self.rowconfigure(i, weight=1)

        self.columnconfigure(1, weight=0)
        self.rowconfigure(1, weight=0)


        main_frame = tk.Frame(self, bd=6, relief="flat")
        main_frame.grid(row=1, column=1) 


        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        self.user_score = 0
        self.comp_score = 0
        self.draws = 0


        self.user_label = tk.Label(main_frame, text="Your choice: —", font=("Helvetica", 12))
        self.user_label.grid(row=0, column=0, padx=8, pady=6, sticky="w")

        self.comp_label = tk.Label(main_frame, text="Computer choice: —", font=("Helvetica", 12))
        self.comp_label.grid(row=0, column=1, padx=8, pady=6, sticky="e")

        self.result_label = tk.Label(main_frame, text="Make a move!", font=("Helvetica", 14, "bold"))
        self.result_label.grid(row=1, column=0, columnspan=2, pady=(2,12))

        
        btn_frame = tk.Frame(main_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=6, pady=6)

        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)
        btn_frame.columnconfigure(2, weight=1)

        self.rock_btn = tk.Button(btn_frame, text="✊ Rock", command=lambda: self.play(0))
        self.rock_btn.grid(row=0, column=0, padx=6, pady=6, sticky="ew")

        self.paper_btn = tk.Button(btn_frame, text="✋ Paper", command=lambda: self.play(1))
        self.paper_btn.grid(row=0, column=1, padx=6, pady=6, sticky="ew")

        self.scissors_btn = tk.Button(btn_frame, text="✌️ Scissors", command=lambda: self.play(2))
        self.scissors_btn.grid(row=0, column=2, padx=6, pady=6, sticky="ew")


        self.score_label = tk.Label(main_frame, text=self._score_text(), font=("Helvetica", 11))
        self.score_label.grid(row=3, column=0, columnspan=2, pady=(8,6))

   
        control_frame = tk.Frame(main_frame)
        control_frame.grid(row=4, column=0, columnspan=2, pady=(6,0))
        control_frame.columnconfigure(0, weight=1)
        control_frame.columnconfigure(1, weight=1)

        self.reset_btn = tk.Button(control_frame, text="Reset", width=10, command=self.reset)
        self.reset_btn.grid(row=0, column=0, padx=6, sticky="e")

        self.exit_btn = tk.Button(control_frame, text="Exit", width=10, command=self.on_exit)
        self.exit_btn.grid(row=0, column=1, padx=6, sticky="w")

      
        self.bind("<r>", lambda e: self.play(0))
        self.bind("<p>", lambda e: self.play(1))
        self.bind("<s>", lambda e: self.play(2))

    def _score_text(self):
        return f"Score — You: {self.user_score}    Computer: {self.comp_score}    Draws: {self.draws}"

    def play(self, user_choice_idx):
        comp_choice_idx = random.randint(0, 2)
        user_name = CHOICES[user_choice_idx]
        comp_name = CHOICES[comp_choice_idx]

        self.user_label.config(text=f"Your choice: {user_name}")
        self.comp_label.config(text=f"Computer choice: {comp_name}")

        if user_choice_idx == comp_choice_idx:
            result_text = "It's a DRAW!"
            self.draws += 1
        elif (user_choice_idx - comp_choice_idx) % 3 == 1:
            result_text = "You WIN! 🎉"
            self.user_score += 1
        else:
            result_text = "Computer WINS! 🤖"
            self.comp_score += 1

        self.result_label.config(text=result_text)
        self.score_label.config(text=self._score_text())

    def reset(self):
        self.user_score = self.comp_score = self.draws = 0
        self.user_label.config(text="Your choice: —")
        self.comp_label.config(text="Computer choice: —")
        self.result_label.config(text="Make a move!")
        self.score_label.config(text=self._score_text())

    def on_exit(self):
        if messagebox.askyesno("Exit", "Are you sure you want to quit?"):
            self.destroy()

if __name__ == "__main__":
    app = RPSGame()
    app.mainloop()

**Rock Paper Scissors (Tkinter GUI)**

A simple Rock–Paper–Scissors desktop game built with Python and Tkinter. Friendly, responsive UI that stays centered when the window is resized or maximized. Keeps score and supports keyboard shortcuts.

**Features**

Play Rock / Paper / Scissors against the computer
Scoreboard: wins, losses, draws
Keyboard shortcuts: R = Rock, P = Paper, S = Scissors
Reset and Exit buttons
Responsive UI that stays centered in full screen

**Requirements**

Python 3.7+
Tkinter (ships with standard Python on most platforms)
No external libraries required.

**Installation**
Make sure Python is installed:
python --version

Save the GUI script (for example Main.py) into a folder.

**Run**
From the folder where the script is saved run: python Main.py


(Replace the filename with whatever you named it.)

**Usage**

Click one of the three buttons: Rock, Paper, or Scissors.
Or press R, P, or S on the keyboard to make a move.
The app displays your choice, the computer choice, the round result, and updates the scoreboard.
Use Reset to clear scores. Use Exit to quit (confirmation dialog appears).

**How it works (brief)**
Computer choice is random (random.randint(0,2)).
Winner decided by modular arithmetic:
If same index → draw
If (user - comp) % 3 == 1 → user wins
Otherwise → computer wins
This keeps the logic compact and correct for the Rock→Paper→Scissors cycle.

**Customization ideas**
Add images on the buttons (tk.PhotoImage) for nicer visuals.
Add a “Best of N” match mode (first to N wins).
Play sounds on win/lose/draw.
Make UI themeable (fonts, colors).
Bundle into an executable with pyinstaller: pyinstaller --onefile rps_gui_centered.py

**Troubleshooting**
If the maximize button is disabled: ensure the script does not call self.resizable(False, False). The provided version enables resizing (self.resizable(True, True)).
If Tkinter import fails on Linux, install the system package, e.g. on Debian/Ubuntu:
sudo apt-get install python3-tk

**Screenshot**

<img width="406" height="270" alt="image" src="https://github.com/user-attachments/assets/3e1abbea-e06e-400f-9472-234f17afcde0" />


**License**

MIT — feel free to reuse or modify.

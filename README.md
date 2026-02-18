🧠 H Programming Language (GUI Version)

H is a Turkish-based, beginner-friendly mini programming language.
This version runs with a graphical interface (GUI) and uses popup input windows.

🚀 Features

✔ Turkish-style simple commands
✔ Graphical user interface (GUI)
✔ Popup input windows
✔ Variable support
✔ Comment lines
✔ Error messages with line numbers

💻 Installation

Python must be installed on your system.

To run the program:

python h_gui.py

When the program starts, you will see a code editor window.

▶ How to Use

Write your H code in the top editor area

Click the RUN button

If the program needs input, a popup window will appear

Output will appear in the black console area below

🧩 Commands
📝 yaz (print)

Prints text to the screen.

yaz "Hello world"

Print a variable:

name = "Ahmet"
yaz name
⌨ input

Gets input from the user.

input name

A popup window will appear and ask for input.

📦 Variable assignment
x = 10
name = "Mehmet"

Copy from another variable:

y = x
💬 Comment line
# this is a comment

Ignored by the program.

🧪 Example Program
yaz "What is your name?"
input name

age = 15

yaz "Hello"
yaz name
yaz age
📦 Create EXE (one-click run)

Install PyInstaller:

pip install pyinstaller

Then run:

pyinstaller --onefile --windowed h_gui.py

The executable file will be created in the dist folder.

⚠ Notes

Commands must be lowercase

Errors show the line number

If input is canceled, the program stops

🔮 Future Plans

if conditions

loops

math operations

run .h files

syntax highlighting

❤️ About

This project is developed for learning purposes.
Everyone is welcome to contribute.

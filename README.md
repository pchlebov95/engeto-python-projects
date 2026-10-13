Engeto Python Projects 🚀
Welcome to my repository with milestone projects from the Engeto course. Both projects focus on clean code and robust input validation.

📁 Project Overview

# Text Analyzer (My first Engeto project)

## What is this project about?
I wrote a simple command-line program that handles user login and analyzes text. It looks at the text and counts things like total words, capital letters, or numbers. I also refactored the original code into clean, separate functions, so it is ready for automated QA testing in the future.

## What it can do:
* **Login check:** It asks for a username and password and checks if the user is in the system.
* **Text analysis:** It counts total words, words starting with a capital letter, words in ALL CAPS, lowercase words, and numbers (it also adds the numbers together).
* **Star chart:** It prints a simple bar chart using stars (`*`) to show word length distribution.

## How I wrote it:
* **PEP 8 compliant:** The code looks clean and follows official Python formatting rules (like proper spacing and naming).
* **Functions over monolith:** The code is modular, using `def` blocks instead of one long script.
* **Basic inputs check:** The app won't crash if someone types a letter instead of a number, or inputs a number out of range.


2. Bulls & Cows Game
Description: Terminal implementation of the classic logical guessing game.
Key Features: Secret four-digit number generation, player attempt tracking, and strict evaluation of "bulls" and "cows".
Best Practices: PEP 8 styling, defensive while loops for safe user inputs, and input validation to filter out duplicates or letters.
Tech Stack: Python 3, random module.

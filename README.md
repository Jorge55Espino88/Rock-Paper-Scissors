# Rock, Paper, Scissors (OOP Version) 👊 ✋ ✂️

A structural, Object-Oriented Programming (OOP) implementation of the classic Rock, Paper, Scissors game built in Python. This project showcases clean state management inside classes, secure terminal user input loops, and architectural optimization following the DRY (Don't Repeat Yourself) principle.

## 🚀 Key Features

* **Object-Oriented Architecture:** Entire game logic, score tracking, and visual assets are encapsulated inside an independent `RPS` class wrapper, ensuring modularity.
* **Memory-Safe Validation Loops:** Replaced risky recursive function processing with standard iterative `while` checks, completely eliminating memory vulnerability bugs like stack overflow during input validation.
* **DRY Method Optimization:** Implements a centralized `end_game()` method to handle exit scoring and program termination cleanly, reducing code redundancy across separate execution blocks.
* **Data Mapping Pattern:** Leverages native Python dictionaries to dynamically bind core logical elements (`rock`) with localized user interface outputs (Emojis).
* **Logical UX Flow:** Re-architected execution sequence to ensure graphic visual elements display matchups before calculating win/loss evaluation conditions.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **Core Libraries:** `random`, `sys` (Standard Library)
* **Design Patterns:** Object-Oriented Programming (OOP), Data-Driven Presentation, DRY Principle.

## 📦 Installation & Execution

1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/rps-oop.git](https://github.com/YOUR_USERNAME/rps-oop.git)

2. Navigate to the project directory
3. Run the application

🎮 How to Play
1. Run the script, and the application will welcome you and prompt your choice: "Rock, Paper, Scissors: >> "

2. Enter your move (rock, paper, or scissors). The system automatically handles upper/lowercase variations and accidental trailing spaces.

3. If an invalid input is entered, a secure protection loop forces a re-entry without penalizing or crashing the game execution.

4. The console displays a stylized layout showing your move alongside the AI's randomized choice using custom Emojis, followed immediately by the round outcome and the live scoreboard.

5. Type exit at any time to trigger the final scorecard display and terminate the session.
import random
import sys

class RPS:
    def __init__(self):
        print("Welcome to the RPS game!")

        self.moves: dict = {
            "rock": "👊",
            "paper": "✋",
            "scissors": "✂️"
        }

        self.valid_moves: list[str] = list(self.moves.keys())
        self.score = {
            "User": 0,
            "AI": 0
        }

    def end_game(self):
        """Prints the final scores and terminates the application cleanly."""
        print("\nThanks for playing! Final Score:")
        print(f"User: {self.score['User']} | AI: {self.score['AI']}")
        sys.exit()

    def play_game(self):
        user_move: str = input("Rock, Paper, Scissors: >> ").lower()

        if user_move == "exit":
            self.end_game()

        while user_move not in self.valid_moves:
            print("Invalid move. Please enter a valid move.")
            user_move = input("Rock, Paper, Scissors: >> ").lower()
            if user_move == "exit":
                self.end_game()

        # AI generates its random move
        ai_move = random.choice(self.valid_moves)

        # Display the matchup with emojis first, then calculate the outcome
        self.display_moves(user_move, ai_move)
        self.check_move(user_move, ai_move)

    def display_moves(self, user_move: str, ai_move: str):
        # Leverage the dictionary mapping to extract the corresponding emojis
        user_emoji = self.moves[user_move]
        ai_emoji = self.moves[ai_move]

        print("\n----- MATCH -----")
        print(f"Your move: {user_move.capitalize()} {user_emoji}")
        print(f"AI move:   {ai_move.capitalize()} {ai_emoji}")
        print("-----------------")

    def check_move(self, user_move: str, ai_move: str):
        if user_move == ai_move:
            print("It's a tie!")
        elif (user_move == "rock" and ai_move == "scissors") or \
                (user_move == "scissors" and ai_move == "paper") or \
                (user_move == "paper" and ai_move == "rock"):
            self.score["User"] += 1
            print("🎉 You win! 🎉")
        else:
            self.score["AI"] += 1
            print("💻 AI wins! 💻")

        # Display the updated score board immediately after the result
        print(f"Total score -> User: {self.score['User']} | AI: {self.score['AI']}")

if __name__ == '__main__':
    rps = RPS()
    while True:
        rps.play_game()
from escape_puzzle import Escape_puzzle

class CodeVault(Escape_puzzle):
    def __init__(self):
        super().__init__("Code Vault", 5152)

    def display_puzzle(self):
        print(f"====={self.puzzle_name}=====")
        print()
        print("Combine the following clues:")
        print()
        print("1. Number of letters in the decoded\n message from Puzzle 1:")
        print()
        print("Original security code from Puzzle 2:")
        print()
        print("3. Number of puzzles before this vault")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        answer = user_answer.strip()

        if len(answer) != 4 or not answer.isdigit():
            self.record_attempt()
            return False

        if self.is_correct(answer):
            self.marked_solved()
            return True
        else:
            self.record_attempt()
            return False
        
        
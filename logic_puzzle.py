from escape_puzzle import Escape_puzzle

class LogicPuzzle(Escape_puzzle):
    def __init__(self):
        super().__init__("Logic terminal", 15)

    def display_puzzle(self):
        print(f"====={self.puzzle_name}=====")
        print()
        print("A security code is multiplied by 3")
        print("then increased by 12.")
        print("The result is 57")
        print()
        print("What is the original security code?")

    def check_answer(self, user_answer):
        
        try:
            answer = int(user_answer.strip())
        except ValueError:
            self.record_attempt()
            return False

     
        if self.is_correct(answer):
            self.marked_solved()
            return True
        else:
            self.record_attempt()
            return False
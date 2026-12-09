from escape_puzzle import Escape_puzzle

class CipherPuzzle(Escape_puzzle):
    def __init__(self):
        super().__init__("Cipher terminal", "PISAY")
        

    def display_puzzle(self):
        print(f"====={self.puzzle_name}=====")
        print()
        print("decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position \n backward in the alphabet.")
       

    def check_answer(self, user_answer):
        answer = user_answer.upper().strip()

        if self.is_locked_out()  or  self.get_status():
            return False
        
        elif self.is_correct(answer):
            self.marked_solved()
            return True
        else:
            self.record_attempt()
            return False


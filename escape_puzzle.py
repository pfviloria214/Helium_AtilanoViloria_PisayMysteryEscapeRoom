from abc import ABC, abstractmethod

class Escape_puzzle(ABC):
    def __init__(self,puzzle_name,answer):
        self.puzzle_name = puzzle_name
        self._answer = answer
        self._solved = False
        self._attempts = 0

    def get_status(self):
        return self._solved

    def get_attempts(self):
        return self._attempts

    def is_correct(self,user_answer):
        if str(user_answer) == str(self._answer):
            return True
        else:
            return False

    def marked_solved(self):
        self._solved = True

    def record_attempt(self):
        if self._attempts < 3:
            self._attempts += 1
       

    def is_locked_out(self):
        if self._attempts == 3 and self._solved is False:
            return True
        else:
            return False

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self,user_answer):
        pass
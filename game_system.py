from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_terminal = LogicPuzzle()
code_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_terminal, code_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    answer = input("Enter your answer: ")
    result = puzzle.check_answer(answer)
    if result == True:
        print("Correct! You have solved the puzzle.")
    elif result == False:
        print("Incorrect answer. Please try again.")
        print(f"Attempts remaining: {3 - puzzle.get_attempts()}")

    if puzzle.get_attempts() == 2 :
        print("final attempt remaining. Be careful!")

    return result

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
        else:
            pass

    return None

def view_progress():
    print("======Puzzle Progress:=====)")
    current_puzzle = get_current_puzzle()

    for index, puzzle in enumerate(escape_puzzles):
        if puzzle.get_status():
            print(f"{index + 1}. {puzzle.puzzle_name} - SOLVED")
        elif puzzle is current_puzzle:
            if puzzle.is_locked_out():
                print(f"{index + 1}. {puzzle.puzzle_name} - SECURITY LOCKED")
            else:
                print(f"{index + 1}. {puzzle.puzzle_name} - AVAILABLE")
        else:
            print(f"{index + 1}. {puzzle.puzzle_name} - LOCKED")

def view_attempts():
    total_attempts = 0
    print("======Incorrect Attempts=====")
    for index, puzzle in enumerate(escape_puzzles):
        print(f"{index + 1}. {puzzle.puzzle_name} - Attempts: {puzzle.get_attempts()}")

        total_attempts += puzzle.get_attempts()
    print()
    print(f"Total incorrect attempts: {total_attempts}")


           
def solve_current_puzzle():
    current_puzzle = get_current_puzzle()
    if current_puzzle is None:
        print("Congratulations! You have solved all the puzzles.")
        return

    elif current_puzzle.is_locked_out():
        print("You have been locked out of this puzzle.")
        return

    solve_puzzle = run_puzzle(current_puzzle)

    if solve_puzzle == True:
        next_puzzle = get_current_puzzle()
        if next_puzzle is not None:
            print(f"Next challenge unlocked: {next_puzzle.puzzle_name} is now AVAILABLE!.")

        else:
            print("Congratulations! You have solved all the puzzles.")
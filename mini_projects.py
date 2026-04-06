import random
import time
import numpy as np

# ╔══════════════════════════════════════════════════════╗
#   MINI PROJECTS SUITE  —  NIT Hamirpur
# ╔══════════════════════════════════════════════════════╝

# ─────────────────────────────────────────────────────────
#  SHARED UTILITIES
# ─────────────────────────────────────────────────────────

def clear_line():
    print()

def divider():
    print("─" * 54)

def header(title):
    print("\n" + "=" * 54)
    print(f"  {title}")
    print("=" * 54)


# ─────────────────────────────────────────────────────────
#  PROJECT 1 — HIGH-LOW BETTING GAME
# ─────────────────────────────────────────────────────────

def betting_game():
    header("HIGH-LOW BETTING GAME")
    print("  Start balance : $100")
    print("  Guess whether the next die roll (1–100)")
    print("  will be higher or lower than the current one.")
    print("  Type 'q' at any bet prompt to quit.\n")

    balance      = 100
    current_roll = random.randint(1, 100)
    round_num    = 1

    while balance > 0:
        divider()
        print(f"  Round {round_num}  |  Balance: ${balance}")
        print(f"  Current roll: {current_roll}")
        divider()

        # ── Get bet ──
        while True:
            raw = input(f"  Enter bet (1–{balance}), or 'q' to quit: ").strip().lower()
            if raw == 'q':
                print(f"\n  You quit with ${balance}. See you next time!")
                return
            if not raw.isdigit():
                print("  Please enter a whole number.")
                continue
            bet = int(raw)
            if bet < 1 or bet > balance:
                print(f"  Bet must be between 1 and {balance}.")
                continue
            break

        # ── Get guess ──
        while True:
            guess = input("  Higher or lower? (h / l): ").strip().lower()
            if guess in ('h', 'l'):
                break
            print("  Enter 'h' for higher or 'l' for lower.")

        # ── Roll ──
        next_roll = random.randint(1, 100)
        print(f"\n  Next roll: {next_roll}")

        if next_roll == current_roll:
            print("  Tie! No money lost or gained.")
        elif (guess == 'h' and next_roll > current_roll) or \
             (guess == 'l' and next_roll < current_roll):
            balance += bet
            print(f"  Correct! +${bet}  →  Balance: ${balance}")
        else:
            balance -= bet
            print(f"  Wrong!   -${bet}  →  Balance: ${balance}")

        current_roll = next_roll
        round_num   += 1

    divider()
    print(f"  You're broke after {round_num - 1} rounds! Game over.")


# ─────────────────────────────────────────────────────────
#  PROJECT 2 — WPM CALCULATOR
# ─────────────────────────────────────────────────────────

SENTENCES = ["Akansha maam is the best teacher in the world for giving me 10 sgpa.",
    "The quick brown fox jumps over the lazy dog.",
    "Practice makes perfect, so keep on typing every day.",
    "Python is a great language for beginners and experts alike.",
    "The sun sets slowly behind the mountains in the evening.",
    "Reading books regularly helps improve your vocabulary and focus.",
    "She sells seashells by the seashore on sunny afternoons.",
    "A journey of a thousand miles begins with a single step.",
    "Good code is like a good joke, it needs no explanation.",
    "The early bird catches the worm before sunrise every morning.",
    "Learning to type fast is a skill that saves a lot of time.",
]


def calculate_wpm(text, elapsed_seconds):
    word_count = len(text.split())
    minutes    = elapsed_seconds / 60
    return round(word_count / minutes)


def calculate_accuracy(original, typed):
    orig_words  = original.split()
    typed_words = typed.split()
    total       = len(orig_words)
    correct     = sum(
        1 for i in range(min(len(typed_words), total))
        if typed_words[i] == orig_words[i]
    )
    return round((correct / total) * 100, 1), correct, total


def show_mistakes(original, typed):
    orig_words  = original.split()
    typed_words = typed.split()
    errors = [
        (i + 1, orig_words[i], typed_words[i])
        for i in range(min(len(typed_words), len(orig_words)))
        if typed_words[i] != orig_words[i]
    ]
    for i in range(len(typed_words), len(orig_words)):
        errors.append((i + 1, orig_words[i], "[missing]"))

    if errors:
        print("\n  Mistakes:")
        for pos, expected, got in errors:
            print(f"    Word {pos:>2}: expected '{expected}'  →  got '{got}'")
    else:
        print("\n  No mistakes — perfect typing!")


def wpm_calculator():
    header("WORD-PER-MINUTE CALCULATOR")
    print("  Type the sentence shown as fast and accurately")
    print("  as you can, then press ENTER.\n")

    while True:
        sentence = random.choice(SENTENCES)

        divider()
        print(f"  {sentence}")
        divider()
        input("  Press ENTER when ready...")

        print("\n  GO!\n  ", end="", flush=True)
        start      = time.time()
        user_input = input()
        elapsed    = time.time() - start

        if not user_input.strip():
            print("  You didn't type anything. Try again.\n")
            continue

        wpm                      = calculate_wpm(user_input, elapsed)
        accuracy, correct, total = calculate_accuracy(sentence, user_input)

        divider()
        print("  RESULTS")
        divider()
        print(f"  Time taken : {round(elapsed, 2)}s")
        print(f"  Speed      : {wpm} WPM")
        print(f"  Accuracy   : {accuracy}%  ({correct}/{total} words correct)")

        if accuracy == 100 and wpm >= 60:
            print("\n  Excellent! Perfect accuracy and great speed.")
        elif accuracy >= 90 and wpm >= 40:
            print("\n  Good job! Keep practising to improve further.")
        elif accuracy >= 70:
            print("\n  Not bad. Focus on accuracy before chasing speed.")
        else:
            print("\n  Keep practising — slow down and type carefully.")

        show_mistakes(sentence, user_input)
        divider()

        again = input("\n  Try another sentence? (y / n): ").strip().lower()
        if again != 'y':
            break
        print()


# ─────────────────────────────────────────────────────────
#  PROJECT 3 — MATRIX CALCULATOR
# ─────────────────────────────────────────────────────────

def get_row(label):
    while True:
        try:
            row = list(map(float, input(f"  {label}: ").split()))
            if len(row) != 2:
                print("  Please enter exactly 2 numbers.")
                continue
            return row
        except ValueError:
            print("  Invalid input. Numbers only.")


def build_matrix(name):
    print(f"\n  Enter values for {name} (2x2):")
    r1 = get_row("Row 1")
    r2 = get_row("Row 2")
    mat = np.array([r1, r2])
    print(f"\n  {name}:\n{mat}")
    return mat


def matrix_calculator():
    header("MATRIX MATH CALCULATOR")
    print("  Works with 2×2 matrices.")
    print("  Enter each row as two space-separated numbers.\n")

    while True:
        A = build_matrix("Matrix A")
        B = build_matrix("Matrix B")

        print("\n  Operations:")
        print("  1. Add  (A + B)")
        print("  2. Multiply  (A × B, dot product)")
        print("  3. Transpose of A")
        print("  4. Determinant of A")
        print("  5. Inverse of A (if it exists)")

        choice = input("\n  Enter choice (1–5): ").strip()

        divider()
        if choice == '1':
            print("  A + B =")
            print(A + B)
        elif choice == '2':
            print("  A × B =")
            print(A @ B)
        elif choice == '3':
            print("  Transpose of A =")
            print(A.T)
        elif choice == '4':
            det = round(np.linalg.det(A), 4)
            print(f"  det(A) = {det}")
        elif choice == '5':
            det = np.linalg.det(A)
            if abs(det) < 1e-10:
                print("  Matrix A is singular — inverse does not exist.")
            else:
                print("  Inverse of A =")
                print(np.round(np.linalg.inv(A), 4))
        else:
            print("  Invalid choice.")

        divider()
        again = input("  Do another matrix operation? (y / n): ").strip().lower()
        if again != 'y':
            break
        print()


# ─────────────────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────────────────

def main_menu():
    while True:
        print("\n" + "=" * 54)
        print("   MINI PROJECTS SUITE")
        print("=" * 54)
        print("  1.  High-Low Betting Game")
        print("  2.  WPM Calculator")
        print("  3.  Matrix Calculator")
        print("  0.  Exit")
        print("─" * 54)

        choice = input("  Choose a project (0–3): ").strip()

        if choice == '1':
            betting_game()
        elif choice == '2':
            wpm_calculator()
        elif choice == '3':
            matrix_calculator()
        elif choice == '0':
            print("\n  Goodbye! — NIT Hamirpur Mini Projects\n")
            break
        else:
            print("  Invalid choice. Enter 0, 1, 2, or 3.")


# ─────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    main_menu()

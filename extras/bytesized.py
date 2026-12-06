"""ByteSized terminal edition: the bonus Python version from docs/BUILD_GUIDE.md.
Idea by Brecon · Code by Claude (Anthropic).
Run: python bytesized.py
"""
import random

FACTS = [
    {"cat": "Networking", "text": "The first ARPANET message was 'LO'. The system crashed after 2 letters."},
    {"cat": "Cyber", "text": "A zero-day is a flaw the vendor has had zero days to fix."},
    {"cat": "Tech", "text": "The first computer 'bug' was a real moth, found in 1947."},
]

QUIZ = [
    {"q": "Which port does HTTPS use?", "a": ["80", "443", "22", "53"], "c": 1, "e": "HTTPS uses 443."},
    {"q": "What does DNS do?", "a": ["Encrypts traffic", "Turns names into IPs", "Blocks malware", "Assigns MACs"], "c": 1, "e": "DNS is the internet's phone book."},
    {"q": "How many bits in IPv4?", "a": ["16", "32", "64", "128"], "c": 1, "e": "4 octets x 8 bits = 32."},
]

def fun_fact():
    fact = random.choice(FACTS)
    print(f"\n[{fact['cat']}] {fact['text']}\n")

def quiz():
    score = 0
    questions = random.sample(QUIZ, len(QUIZ))   # shuffled copy
    for n, q in enumerate(questions, start=1):
        print(f"\nQ{n}: {q['q']}")
        for i, option in enumerate(q["a"], start=1):
            print(f"  {i}. {option}")
        answer = input("Your answer (number): ").strip()
        if answer.isdigit() and int(answer) - 1 == q["c"]:
            print("Correct!", q["e"])
            score += 1
        else:
            print("Not quite.", q["e"])
    print(f"\nYou scored {score}/{len(questions)}")

def binary_game():
    target = random.randint(0, 255)
    guess = input(f"\nWrite {target} in 8-bit binary: ").strip()
    correct = format(target, "08b")
    print("Correct!" if guess == correct else f"It's {correct}")

while True:
    choice = input("\n1) Fun fact  2) Quiz  3) Binary game  q) Quit: ").strip().lower()
    if choice == "1": fun_fact()
    elif choice == "2": quiz()
    elif choice == "3": binary_game()
    elif choice == "q": break

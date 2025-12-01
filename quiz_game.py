#!/usr/bin/env python3
# Shebang tells Unix-like shells to locate and run Python 3 via PATH.

# List of dictionaries that ensures each question keeps its own prompt, choices,
# and answer key packed together instead of managing three separate lists.
questions = [
    {
        "prompt": "What is the core of Harry Potter's wand?",
        "options": ["A. Dragon heartstring", "B. Unicorn hair", "C. Phoenix feather", "D. Veela hair"],
        # Stored as a single letter instead of the full option string so
        # that grading can compare directly against normalized user input.
        "answer": "C"
    },
    {
        "prompt": "Which Hogwarts house is known for valuing intelligence, wit, and learning?",
        "options": ["A. Gryffindor", "B. Slytherin", "C. Hufflepuff", "D. Ravenclaw"],
        "answer": "D"
    },
    {
        "prompt": "What platform at King's Cross Station does the Hogwarts Express depart from?",
        "options": ["A. Platform 9 ¾", "B. Platform 10 ½", "C. Platform 8 ¼", "D. Platform 7 ¾"],
        "answer": "A"
    },
    {
        "prompt": "What position does Harry play on the Gryffindor Quidditch team?",
        "options": ["A. Chaser", "B. Keeper", "C. Beater", "D. Seeker"],
        "answer": "D"
    },
    {
        "prompt": "What form does Hermione Granger’s Patronus take?",
        "options": ["A. A hare", "B. An otter", "C. A doe", "D. A terrier"],
        "answer": "B"
    },
    {
        "prompt": "What is the name of the three-headed dog that guards the trapdoor in The Sorcerer's Stone?",
        "options": ["A. Fang", "B. Norbert", "C. Fluffy", "D. Aragog"],
        "answer": "C"
    },
    {
        "prompt": "Which spell is used to disarm an opponent?",
        "options": ["A. Stupefy", "B. Expelliarmus", "C. Protego", "D. Petrificus Totalus"],
        "answer": "B"
    },
    {
        "prompt": "Who was the Half-Blood Prince?",
        "options": ["A. Tom Riddle", "B. Sirius Black", "C. Severus Snape", "D. Albus Dumbledore"],
        "answer": "C"
    },
    {
        "prompt": "What is the name of the village where the Potter family lived in hiding?",
        "options": ["A. Little Hangleton", "B. Tinworth", "C. Ottery St Catchpole", "D. Godric's Hollow"],
        "answer": "D"
    },
    {
        "prompt": "In The Deathly Hallows, what object did Dumbledore leave to Ron Weasley in his will?",
        "options": ["A. A Golden Snitch", "B. The Deluminator", "C. The Tales of Beedle the Bard", "D. The Sword of Gryffindor"],
        "answer": "B"
    }
]

def run_quiz(questions):
    """Run a multiple-choice quiz in the terminal and print the final score."""
    # Local accumulator; resets to 0 on every call so runs don't leak its real state.
    score = 0

    # Iterates each dict by value, which is cleaner than range(len(questions))
    # since we don't need the question index.
    for question in questions:
        print(question["prompt"])

        # Unpack the list of formatted choice strings and print each on its own line.
        for option in question["options"]:
            print(option)

        # input() always returns a str; .upper() normalizes "a"/"A" before comparison.
        answer = input("Enter your answer (A, B, C or D): ").upper()
        
        if answer == question["answer"]:
            print("Correct, hooray!!\n")
            score += 1  # Short for score = score + 1.
        else:
            print("Wrong, LOSERRR!!! The correct answer was", question["answer"], "\n")

    # f-string evaluates expressions at runtime.
    # len(questions) makes the total stay accurate even if items are added or removed from the list.
    print(f"You got {score} out of {len(questions)} questions correct.")

# Entry point: passes the module-level 'questions' list as the 'questions' parameter.
run_quiz(questions)
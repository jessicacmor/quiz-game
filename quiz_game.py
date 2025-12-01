#!/usr/bin/env python3

questions = [
    {
        "prompt": "What is the core of Harry Potter's wand?",
        "options": ["A. Dragon heartstring", "B. Unicorn hair", "C. Phoenix feather", "D. Veela hair"],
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
    score = 0
    for question in questions:
        print(question["prompt"])
        for option in question["options"]:
            print(option)
        answer = input("Enter your answer (A, B, C or D): ").upper()
        if answer == question["answer"]:
            print("Correct, hooray!!\n")
            score += 1
        else:
            print("Wrong, LOSERRR!!! The correct answer was", question["answer"], "\n")

    print(f"You got {score} out of {len(questions)} questions correct.")

run_quiz(questions)
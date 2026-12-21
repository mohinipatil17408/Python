
class QuizGame:

    def __init__(self):
        self.score = 0

        self.questions = [
            {
                "question": "1. Which language is used for AI?",
                "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
                "answer": "B"
            },
            {
                "question": "2. Which is the largest planet?",
                "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
                "answer": "C"
            },
            {
                "question": "3. What is the full form of CPU?",
                "options": [
                    "A. Central Processing Unit",
                    "B. Computer Personal Unit",
                    "C. Central Program Utility",
                    "D. Control Processing Unit"
                ],
                "answer": "A"
            },
            {
                "question": "4. Which symbol is used for comments in Python?",
                "options": ["A. //", "B. #", "C. /*", "D. @"],
                "answer": "B"
            },
            {
                "question": "5. How many bits are in one byte?",
                "options": ["A. 4", "B. 16", "C. 8", "D. 32"],
                "answer": "C"
            }
        ]

    def start_quiz(self):
        print("\n===== WELCOME TO QUIZ GAME =====")

        name = input("Enter your name: ")

        for q in self.questions:
            print("\n" + q["question"])

            for option in q["options"]:
                print(option)

            choice = input("Enter your answer (A/B/C/D): ").upper()

            if choice == q["answer"]:
                print("Correct Answer!")
                self.score += 1
            else:
                print("Wrong Answer!")
                print("Correct answer is:", q["answer"])

        self.show_result(name)

    def show_result(self, name):
        print("\n===== QUIZ RESULT =====")
        print("Player Name:", name)
        print("Total Questions:", len(self.questions))
        print("Correct Answers:", self.score)
        print("Wrong Answers:", len(self.questions) - self.score)

        percentage = (self.score / len(self.questions)) * 100
        print("Percentage:", percentage, "%")

        if percentage >= 80:
            print("Excellent Performance!")
        elif percentage >= 50:
            print("Good Performance!")
        else:
            print("Keep Practicing!")


game = QuizGame()
game.start_quiz()

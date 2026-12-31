questionbank = [
	{"text": "What is the capital city of France?", "answer": "B"},
	{"text": "Which planet is known as the Red Planet?", "answer": "C"},
	{"text": "How many sides does a hexagon have?", "answer": "B"},
	{"text": "Which ocean is the largest?", "answer": "D"},
	{"text": "What is the chemical symbol for water?", "answer": "C"},
]

options = [
	{"A": "Madrid", "B": "Paris", "C": "Rome", "D": "Lisbon"},
	{"A": "Venus", "B": "Jupiter", "C": "Mars", "D": "Mercury"},
	{"A": "Five", "B": "Six", "C": "Seven", "D": "Eight"},
	{"A": "Atlantic Ocean", "B": "Indian Ocean", "C": "Arctic Ocean", "D": "Pacific Ocean"},
	{"A": "CO2", "B": "O2", "C": "H2O", "D": "NaCl"},
]


def check_answer(guess, answer):
	return guess == answer


score = 0

for question_num in range(len(questionbank)):
	print(questionbank[question_num]["text"])

	for option in options[question_num]:
		print(f"{option}: {options[question_num][option]}")

	guess = input("Enter your answer (A/B/C/D): ").upper()
	is_correct = check_answer(guess, questionbank[question_num]["answer"])

	if is_correct:
		print("Correct Answer")
		score += 1
	else:
		print("Incorrect Answer")
		print(f"The correct answer is {questionbank[question_num]['answer']}")

print(f"Your final score is {score}")
print(f"Your score is {score / len(questionbank) * 100:.0f}%")

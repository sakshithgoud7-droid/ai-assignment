import random

ai_responses = [
    "I enjoy reading books and learning new things.",
    "Yesterday I spent some time thinking about interesting problems.",
    "I like talking with people and sharing ideas.",
    "That's an interesting question.",
    "I'm not completely sure, but it probably depends on the situation."
]

print("===== Turing Test Simulation =====")
print("A judge will ask questions to two participants.")
print("One participant is a human, and the other is an AI.\n")

questions = [
    "What did you do yesterday?",
    "What is your favorite hobby?",
    "Do you like music?",
    "What do you think about technology?"
]

for question in questions:
    print("\nJudge asks:", question)

    human_answer = input("Your answer: ")
    ai_answer = random.choice(ai_responses)

    participants = [human_answer, ai_answer]
    random.shuffle(participants)

    print("\nParticipant A:", participants[0])
    print("Participant B:", participants[1])

    guess = input("\nWho do you think is the AI? (A/B): ").upper()

    if (guess == "A" and participants[0] == ai_answer) or (guess == "B" and participants[1] == ai_answer):
        print("Correct! You identified the AI.")
    else:
        print("Wrong! That response was actually from the human.")

print("\nSimulation finished.")

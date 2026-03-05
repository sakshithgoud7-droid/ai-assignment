# Artificial Intelligence Assignment

## Introduction
This assignment demonstrates some basic concepts of Artificial Intelligence using Python programs. It includes examples of search algorithms and techniques used to distinguish between humans and machines.

## Water Jug Problem using BFS and DFS
The Water Jug Problem is a classic problem used to explain search algorithms in AI. In this problem, there are two jugs with capacities of 4 litres and 3 litres. The goal is to measure exactly 2 litres of water using these jugs.

Each state is represented as (A, B), where A represents the amount of water in Jug A and B represents the amount of water in Jug B. For example, (0,0) means both jugs are empty.

The following operations can be performed:
- Fill a jug
- Empty a jug
- Pour water from one jug to the other

Two search algorithms are used to solve this problem:
- **Breadth First Search (BFS):** Explores states level by level and helps find the shortest path to the goal.
- **Depth First Search (DFS):** Explores one path deeply before trying other possible paths.

## Turing Test
The Turing Test was proposed by Alan Turing to determine whether a machine can behave like a human in conversation. In this program, a judge asks questions to two participants: one human and one AI. The human enters a response, while the program generates a response for the AI. The responses are displayed in random order, and the judge tries to guess which one belongs to the AI.

## CAPTCHA
CAPTCHA is commonly used on websites to verify whether the user is a human. It usually displays random letters and numbers in an image that the user must type correctly.

In this program, Python generates a random combination of letters and numbers and creates a CAPTCHA image using the Pillow library. Some noise lines are added to make it harder for automated programs to read the text. The user must enter the text shown in the image. If the entered text matches the generated CAPTCHA, the user is verified as a human.

## Conclusion
These programs demonstrate basic AI concepts such as search algorithms and human verification techniques. The Water Jug Problem shows how BFS and DFS can be used to explore possible states and reach a goal, while the Turing Test and CAPTCHA illustrate simple methods used to differentiate between humans and machines.

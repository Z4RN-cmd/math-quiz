import time
import random
while True:
    order = input("type 'start' to begin: ")
    if order.lower() == 'start':
        print("welcome to the math quiz!")
        time.sleep(3)
        print("you will have 5 questions to answer...")
        time.sleep(3)
        print("don't use a calculator!")
        time.sleep(1)
        print("questions 1: \n what is 5 + 7?")
        answer1 = input("your answer: ")
        if answer1 == "12":
            print("correct!")
            q2 = input("question 2: what is 9 - 4? \n your answer:")
            if q2 == "5":
                print("correct!")
                q3 = input("question 3: what is 6 * 3?\n your answer:  ")
                if q3 == "18":
                    print("correct!")
                    q4 = input("question 4: what is 15 / 3?\n your answer:  ")
                    if q4 == "5":
                        print("correct!")
                        q5 = input("question 5: what is 8 + 6?\n your answer: ")
                        if q5 == "14":
                            print("congratulations! you answered all questions correctly!")
                        else:
                            print("incorrect.")
                    else:
                        print("incorrect. ")
                else:
                    print("incorrect. ")

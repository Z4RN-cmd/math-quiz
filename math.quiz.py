import random
import time
while True:
    q1 = input("what is 2 + 2?")
    if q1 == "4":
        print("correct!")
        q2 = input("what is 5 * 6?")
        if q2 == "30":
            print("correct!")
            q3 = input("what is 12 / 4?")
            if q3 == "3":
                print("correct! you win!!!")
                print("thanks for playing!")
                time.sleep(3)
                break
            else:
                print("wrong answer, you lose!")
                time.sleep(3)
                break
        else:
            print("wrong answer, you lose!")
            time.sleep(3)
            break
    else:
        print("wrong answer, you lose!")
        time.sleep(3)
        break
    

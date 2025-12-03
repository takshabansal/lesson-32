import random
class FruitQuiz:
    def __init__(self):
        self.fruits={'apple':'red','orange':'orange','watermelon':'green','banana':'yellow','strawberry':'red'}
    def quiz(self):
        while(True):
            fruit, color=random.choice(list(self.fruits.items()))
            print("What is the color of {}".format(fruit))
            user_answer=input()
            if(user_answer.lower()==color):
                print("Correct answer, Here is your 5 million dollar prize (playmoney)")
            else:
                print("Wrong answer, you lost the 5 million dollar mega prize")
            option=int(input("Enter 0, if you wnat to play again otherwise enter 1: "))
            if (option):
                break
print("Welcome to the fruitquiz show")
fq=FruitQuiz()
fq.quiz()
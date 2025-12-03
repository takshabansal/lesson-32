class flashcard:
    def __init__(self, word, meaning):
        self.word=word
        self.meaning=meaning
    def __str__(self):
        return self.word+'( '+self.meaning+' )'
flash=[]
print("welcome to flashcard application")
while(True):
    word=input("enter the question you want to add to flashcard : ")
    meaning=input("enter the answer to the question: ")
    flash.append(flashcard(word, meaning))
    option=int(input("Enter 0, if you want to add another flashcard otherwise enter 1 : "))
    if(option):
        break
print("\nYour flashcards")
for i in flash:
    print(">", i)
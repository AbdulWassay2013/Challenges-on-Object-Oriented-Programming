class flashcard:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word + "(" + self.meaning + ")"
flash = []
print("Welcome To Flash cards Application")
while True:
    word = input("Enter The Name You Want to Add To Flashcards ")
    meaning  = input("Enter The Meaning Of the Word ")
    flash.append(flashcard(word,meaning))
    option = int(input("Enter Zero If you Want to Add Another FlashCard "))
    if (option):
        break
print("Your Flashcards")
for i in flash:
    print(">",i)
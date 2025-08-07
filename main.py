import random
import check_word
words=open(r"C:\Users\amr\OneDrive\Desktop\world_1\words.txt","r")
word_random= random.choice(words.readlines()).strip()
words.close()
for i in range(6):
    user_word = input("Enter a word:")
    state=check_word.check_litter(user_word,word_random)
    print(state)
    if state==["green","green","green","green","green"]:
        print("win")
        break
    else:
        if i == 5:
            print("lose")
            print("The word was:",word_random)
        else:
            print("try again")
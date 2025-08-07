import random
words=open(r"C:\Users\amr\OneDrive\Desktop\words.txt","r")
word_random= random.choice(words.readlines()).strip()
print("Random word selected:", word_random)
words.close()
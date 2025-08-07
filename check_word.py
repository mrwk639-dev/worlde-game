def check_litter(user_word, word_random):
    result=[]
    for i,g in zip(user_word,word_random):
        if g==i:
            result.append("green")
        elif i in word_random:
            result.append("yellow")
        else:
            result.append("red")
    return result

    
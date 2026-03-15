def book(userinput):
    vowels="aeiouAEIOU"
    countvowel=0
    countconsonant=0
    for echkcha in userinput:
        if echkcha.isalpha():
            if (echkcha in vowels):
                countvowel=countvowel+1
            else:
                countconsonant=countconsonant+1
    return countvowel,countconsonant      
countvowel,countconsonant= book("abhay rhoshni geeta brijeshbhai raja bhai ")
print("Vowels:", countvowel)
print("Consonants:", countconsonant)



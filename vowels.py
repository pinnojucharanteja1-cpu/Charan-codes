#the function should return the number bof vowels (a,e,i,o,u)
name=input("enter a name: ")
def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels :
            count+=1
    return count
print(count_vowels(name))


#Create a function that takes a string as input
#counts the number of vowels (a, e, i, o, u) in it

def string():
    a = input("Enter a string : ")

    #counting the each letter vowels.......!
    ca = a.count('a')
    ce = a.count('e')
    ci = a.count('i')
    co = a.count('o')
    cu = a.count('u')

    
    #printing the count of each vowels......
    print("The number of vowel a : ",ca)
    print("The number of vowel e : ",ce)
    print("The number of vowel i : ",ci)
    print("The number of vowel o : ",co)
    print("The number of vowel u : ",cu)

    #Total vowels......
    total = ca+ce+ci+co+cu
    print("Total vowels in the word : ",total)


#printing the results.......
string()


#Create a list for fruit items. Initialize the list with apple, orange, grapes, lemon, and mango. Then, print the items in the list with the heading 'List Items.' After printing, remove apple and orange from the list, add pineapple, and print the list again with the heading 'Updated List

Fruits = ['apple','orange','grapes','lemon','mango']
print('\n' "Listed Items : "+'\n')
for fruit in Fruits:
    print(fruit)

#Removing Items without using remove() \ using python compresion
Fruits = [ i for i in Fruits if i not in ['apple','orange']]


#Adding Items without using append(), using python slicing 
Fruits[len(Fruits):] = ['pineapple']

print('\n'"Updated Lists :"+'\n')
for fruit in Fruits:
    print(fruit)
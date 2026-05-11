#chapter 3 - list and tuples

#list mutable sequances in python and store in square brackets
cars  = ["G-wagon","Range Rover","Lexis","BMW","Audi"]
print(cars)

#accessing elements in a list 
print(cars[0])# giving the element in the first position
print(cars[1])
cars[0] = "Mercedes-Benz" #change the first element in the list
print(cars)
print(len(cars))#gives the number of elements in the list

#List slicing 
marks = [85,45,78,99,98,76]
print(marks[0:2])#gives the first two elements in the list end will be exluded
print(marks[2:])#gives the elements from the third element to the end of the list
print(marks[:4])#gives the first four elements in the list
print(marks[-3:-1])#gives the last three elements in the list excluding the last element#negetive indexing
 

#list methods
fruits = ["apple","banana","orange","papaya"]

fruits.append("grape")#adds an element to the end of the list
print(fruits)

fruits.sort(reverse=True)#sorts the list in reverse alphabetical order
print(fruits)

fruits.reverse()#reverse the order of the list
print(fruits)

fruits.insert(2,"mango")#inserts an element at a specific position in the list
print(fruits)

fruits.remove("banana")#removes the first occurence of an element from the list
print(fruits)

fruits.pop(3)#removes the element at a specific  position in the list and returns it
print(fruits)

#tuples are immutable sequences in python and store in parentheses
 
coodinates = (10,20)
print(coodinates)
print(type(coodinates))

#accessing elements in the tuple

tup = (29,234,566,777,6,555)
print(tup[0])#giving the element in the first position
print(tup[1])

#slicing in tuple
scores = (34,56,87,666,455,)
print(scores[0:3])

#tuple methods
tuple = (1,2,4,5)
tuple.index(4)
print(tuple.index(5))
print(tuple.count(2))

#PRACTICE PROBLEMS
#1
movies = []
mov1 = input("Enter 1st movie: ")
movies.append(mov1)
mov2 = input("Enter 2nd movie: ")
movies.append(mov2)
mov3 = input("Enter 3rd movie: ")
movies.append(mov3)
print(movies)

#2
list = [1,2,1]
list2 = [1,2,1]
copy_list2 = list.copy()
copy_list2.reverse()
if(copy_list2 == list2):
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")

#3
grade = ["A","B","C","D"]
print(grade.count("A"))
print(grade.index("C"))

print(grade.sort())
print(grade)
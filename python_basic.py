#                                 <--PYTHON-->



##Introduction--------------------------------------------------------

# print("Hello World")
# print("Ankurjyorti Sahoo")
# print("My age is 23")
# print("I am Ankurjyoti Sahoo","my age is 23")

##Variable------------------------------------------------------------

# name="Ankur" #String
# age=21 #Int
# price=25.99 #Float

# print(name)
# print(age)
# print(price)
# print("My name is :",name)
# print("My age is :",age)
# print("My price is :",price)

# print(type(name))
# print(type(age))
# print(type(price))

##Print Sum-------------------------------------------------------------

# a=2
# b=5
# sum=a+b
# print(sum)
# print(a+b)

##Expression Execution--------------------------------------------------

# a,b=2,3
# txt="@"
# print(a*txt*b)

# a,b="2",3
# txt="@"
# print((a+txt)*b)

# a,b=2,3
# c=4
# print(a+b*c)

# a,b=12,5
# print(a//b) #closest int called Floor
# print(a/b)

# a,b=-5,2
# print(a%b) #Module or Remainder
# c,d=5,-2
# print(c%d)

##Inputs-------------------------------------------------------------------

# name=input("name :")
# age=int(input("age :"))
# price=float(input("price :"))
# print(name,age,price)
# print("Hi I am",name,"and my age is",age,"and my price is",price)

##Arithmetics Operators------------------------------------------------

# a=5
# b=2
# sum=a+b
# print(sum)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b) #Remainder
# print(a**b) #Power

##Relational Operators-------------------------------------------------

# a=5
# b=4
# print(a==b)
# print(a!=b)
# print(a>=b)
# print(a<=b)
# print(a>b)
# print(a<b)

##Assignment operators-------------------------------------------------
# num1=10
# num2=10
# num3=10
# num4=10
# num5=10
# num1=num1+10 #or num+=10
# num2-=10
# num3*=10
# num4/=10
# num5%=10
# print(num1)
# print(num2)
# print(num3)
# print(num4)
# print(num5)

##Logical OPerators------------------------------------------------------

# a=5
# b=6
# print(not False)
# print(not True)
# print(not (a>b))

# val1=True
# val2=True
# val3=False
# print(val1 and val2)
# print(val1 and val3)
# print(val1 or val2)

##Type Conversion-------------------------------------------------------

# a=float("2")
# b=4.25
# sum=a+b
# print(sum)

# name=input("Enter your name :")
# print("Hello ",name)
# print(type(name))

# name=str(input("Enter your name :"))
# age=int(input("Enter your age :"))
# print("Hello ",name,". I guess your age is",age)

##Practice--------------------------------------------------------------

#Write a program to input 2 numbers and print their sum.

# num1=int(input("Enter 1st number :"))
# num2=int(input("Enter 2nd number :"))
# sum=num1+num2
# print("The sum of your two numbers is :",sum)

#Write a program to input side of a square & print its area.

# side=float(input("Enter the side of the square :"))
# print("Area of the Square is :", side*side)

#Write a program to input 2 floating point numbers & print their average.

# num1=float(input("Enter 1st number :"))
# num2=float(input("Enter 2nd number :"))
# print("Average :",(num1+num2)/2)

#Write a program to input 2 int numbers, a and b.Print True if a is greater than or equal to b. If not print False.

# a=int(input("Enter 1st number :"))
# b=int(input("Enter 2nd number :"))
# print(a>=b)

##String links--------------------------------------------------------

# str4="Hi i am Ankur. I can play games."
# print(str4)
# str5="Hi i am Ankur.\nI can play games." #Next line
# print(str5)
# str6="Hi i am Ankur.\tI can play games." #Tab space
# print(str6)

##Concatenation-------------------------------------------------------

# str1="Hello friends."
# str2="I am Ankurjyoti."
# str3="I am new in this field."
# print(str1+str2+str3)

##Length----------------------------------------------------------------

# str="Hi I am Ankur"
# print(len(str))

##Indexing--------------------------------------------------------------

# a="Hi I am Ankurjyoti Sahoo"
# print(len(a))
# print(a[0])
# print(a[23])
# print(a[2:6])
# print(a[1:18])
# print(a[0:])
# print(a[:23])
# print(a[:24])
# print(a[:len(a)])

##Slicing-------------------------------------------------------------

# a="Hi I am Ankurjyoti Sahoo"
# print(len(a))
# print(a[-23:-1])
# print(a[-23:0])
# print(a[:-12])

##Functions-------------------------------------------------------------

##True, False output or endswith function-------------------------------

# str="I am Ankurjyoti Sahoo"
# print(str.endswith("o"))
# print(str.endswith("am"))
# print(str.endswith("Am"))

##Capitalize------------------------------------------------------------

# str="hi I am Ankurjyoti Sahoo"
# print(str.capitalize()) #Dose't change the main sting, so we need to store this or update the string.
# print(str)
# str=str.capitalize()
# print(str)

##Replace---------------------------------------------------------------

# str="Hi I am Ankurjyoti Sahoo"
# print(str.replace("o","0"))
# print(str.replace("hi","Hello"))
# print(str.replace("Hi","Hello"))

##Find------------------------------------------------------------------

# str="Hi I a Ankurjyoti Sahoo, I love code."
# print(str.find("o")) #Just find the first possible

##Count-----------------------------------------------------------------

# str="Hi I a Ankurjyoti Sahoo, I love code."
# print(str.count("o"))
# print(str.count("I"))
# print(str.count("i"))

##Practices-------------------------------------------------------------

#Write a program to input user's first name and print its length.

# a=str(input("Enter your first name :"))
# print(len(a))

#Write a program to find the occurrence of '$' in a string.

# a="Hi $ I am $ Ankurjyoti Sahoo $, I love $$ code"
# print(a.count("$"))

##Conditional Statement-------------------------------------------------

##License.

# age=int(input("Enter your age :"))
# if(age>=18):
#     print("Can apply for license.")
# else:
#     print("Can't apply for license.")

##Signal.

# sign=int(input("Chose signal color number : 1:Red, 2:Yellow, 3:Green "))
# if(sign==3):
#     print("You may go now.")
# elif(sign==2):
#     print("Look everywhere.")
# else:
#     print("Please stop.")

## Grade students based on marks: marks >= 90 -> "A", 90 > marks >= 80 -> "B", 80 > marks >= 70 -> "C", 70 > marks -> "D"

# mark=float(input("Enter your marks here :"))
# if(mark<=100 and mark>=90):
#     print("Your grade is : A")
# elif(mark<90 and mark>=80):
#     print("Your grade is : B")
# elif(mark<80 and mark>=70):
#     print("Your grade is : C")
# else:
#     print("Your grade is : D")

##Nesting--------------------------------------------------------------

# age=int(input("Enter your age :"))
# if(age>=18):
#     if(age>=60):
#         print("You can't drive your car and can vote.")
#     else:
#         print("You can vote and can drive.")
# else:
#     print("First you need to be eligible.")

##Practices-------------------------------------------------------------

#​Write a program to check if a number entered by the user is odd or even.

# a=int(input("Enter a number :"))
# if(a%2==0):
#     if(a==0):
#         print("Please chose another number except 0")
#     else:
#         print("The number is Even.")
# else:
#     print("The number is Odd.")

#Write a program to find the greatest of 3 numbers entered by the user.

# a=int(input("Enter 1st number :"))
# b=int(input("Enter 2nd number :"))
# c=int(input("Enter 3rd number :"))
# if(a>=b and a>=c):
#     ans=a
# elif(b>=c):
#     ans=b
# else:
#     ans=c
# print("The greatest number is:",ans)

#Write a program to check if a number is a multiple of 7 or not.

# a=int(input("Enter a number :"))
# if(a%7==0):
#     print(a,"is multiply by 7")
# else:
#     print(a,"is not multiply by 7")

##List------------------------------------------------------------------

# list=[94.4, 87.5, 78.65, 45.56]
# print(list)
# print(type(list))
# print(len(list))
# print(list[0])

# student=["Ankur", 86.5, "Digha"]
# print(student)
# student[0]="Error"
# print(student)

##List Slicing----------------------------------------------------------

# marks=[78.2, 85.26, 78.26, 65.59, 78.31]
# print(marks[0:2])

##List Methods----------------------------------------------------------

##Append----------------------------------------------------------------

# list=[1, 2, 3, 5, 8, 7, 9]
# list[1]=6
# print(list)
# list.append(4) #Mutation
# print(list)

##Sorting---------------------------------------------------------------

# list=[1, 3, 2, 5, 8, 7, 9]
# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)

# list=["Apple", "Ant", "Fox", "Lemon", "Dog", "Cow"]
# list.sort()
# print(list)

##Insert----------------------------------------------------------------

# list=["Apple", "Ant", "Fox", "Lemon", "Dog", "Cow"]
# list.insert(1, "Ankur")
# print(list)

##Remove----------------------------------------------------------------

# list=[2, 3, 5, 2]
# list.pop(0)
# print(list)

##Tuple-----------------------------------------------------------------

# tup=(2, 5, 1, 8)
# print(type(tup))
# print(tup)
# print(tup[0])
# print(tup[0])

# tup=()
# print(tup)

# tup=(6,) #, mandatory for single tuple otherwise python thinks it's a int value
# print(tup)

# tup=(2, 8, 9, 5, 8)
# print(tup[0:2])
# print(tup.index(2)) #Returns the index value or position
# print(tup.index(5))
# print(tup.count((8)))

##Practice--------------------------------------------------------------

#WAP to ask the user to enter names of three favorite movies & store them in a list.

# a=str(input("Enter 1st Movie name :"))
# b=str(input("Enter 2nd Movie name :"))
# c=str(input("Enter 3rd Movie name :"))
# list=[a, b, c]
# print("Three Movies are :",list)

#or

# movies=[]
# a=str(input("Enter 1st Movie name :"))
# b=str(input("Enter 2nd Movie name :"))
# c=str(input("Enter 3rd Movie name :"))

# movies.append(a)
# movies.append(b)
# movies.append(c)
# print(movies)


#WAP to check if a list contains a palindrome of elements.(Hint:use copy()method)

# list=[1, 2, 3, 2, 1]
# copy_list=list.copy()
# copy_list.reverse()
# if(list==copy_list):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

#WAP to count the number os students with A grade in the following tuple.

# tup=("C", "D", "A", "A", "B", "B", "A")
# print(tup.count("A"))

#Store the above value in a list & sort them from A to D.

# list=["C", "D", "A", "A", "B", "B", "A"]
# list.sort()
# print(list)

##Dictionary------------------------------------------------------------

# dict={
#     "key" : "values",
#     "name" : "Ankurjyoti",
#     "age" : 21,
#     "subjects" : ["mathematics", "physics", "english"],
#     "tup" : ("mathematics", "physics", 34,56,)
# }
# print(dict)
# print(dict["name"])
# print(dict["subjects"])
# print(dict["tup"])

# dict["surname"]="sahoo" #Add new keys and values
# print(dict)

##Nested Dictionaries------------------------------------------------------

# student={
#     "name" : "Ankurjyoti",
#     "subject" : {
#         "physics" : 97,
#         "mathematics" : 98,
#         "english" : 95
#     }
# }
# print(student)
# print(student["subject"])
# print(student["subject"]["english"])

#Dictionary Methods---------------------------------------------------------

# student={
#     "name" : "Ankurjyoti",
#     "subject" : {
#         "physics" : 97,
#         "mathematics" : 98,
#         "english" : 95
#     },
#     "price" :25
# }
# print(student.keys()) #Print keys
# print(student.values()) #Print values
# print(student.items()) #Print keys and values
# print(student.get("names")) #For wrong keys give None values and execute the next code
# student.update({"city" : "Digha"}) #Add new keys and values and can update the new key's value
# print(student)

##Set----------------------------------------------------------------------

# set={1,2,3,4,5}
# print(type(set))
# set1={1,2,3,2,4,2,4} #Ignored duplicate values
# print(set)
# print(set1)

# a={"Ankur",3,4,"Sahoo"} #Did not print the index wise values
# print(a)

#Empty Set-----------------------------------------------------------------
# a=set()
# print(type(a))

##Set Methods---------------------------------------------------------------

# set={2,"Ankur",60,"Sahoo"}
# print(set)
# set.add(1) #Add
# set.remove(2) #Remove
# set.add((1,2,3,4)) #can add tuple
# #set.add([1,2,3,3]) #Can not add list
# print(set)
# set.clear()#Empty the set
# set.pop() #Remove random elements
# print(set)

#Union Methods--------------------------------------------------------------

# set1={1,2,3,4}
# set2={1,4,3,7}
# print(set1.union(set2))

#Intersection Methods-------------------------------------------------------

# set1={1,2,3,4}
# set2={1,4,3,7}
# print(set1.intersection(set2))

##Practice------------------------------------------------------------------

#Store the following word meanings in a python dictionary : table"a piece of furniture", "list of facts & figure". cat: "a small animal"

# dict={
#     "table" : ["a piece of furniture","list of facts and figure"],
#     "cat" : "a small animal"
# }
# print(dict)
# print(type(dict))

#You are given a list of subjects for students.Assume one classroom is required for 1 subject. How many classrooms are needed by all students.  "python","java","c++","python","javascript","java","python","java","c++","c" 

# set={"python","java","c++","python","javascript","java","python","java","c++","c"}
# print(len(set))

#WAP to enter marks of 3 subjects from the user and store them in a dictionary.Start with an empty dictionary & add one by one . Use subject name as key and marks as value.

# a=int(input("Enter mathematics mark :"))
# b=int(input("Enter physics mark :"))
# c=int(input("Enter english mark :"))
# dict={}
# dict.update({"mathematics" : a})
# dict.update({"physics" : b})
# dict.update({"english" : c})
# print(dict)

#Figure out a way to store 9 & 9.0 as separate values in the set.

# set={9,"9.0"}
# print(set)
#or
# set={("int",9),("float",9.0)}
# print(set)
"""Create a dictionary that contains a list of people and one interesting fact about each of them.
Display each person and his or her interesting fact to the screen. Next, change a fact about one of the people.
Also add an additional person and corresponding fact. Display the new list of people and facts.
Run the program multiple times and notice if the order changes."""

dic={"Jeff":"Is affraid of Dogs.","David":"Plays the piano","Jason":"Can fly an airplane"}
print(dic)
dic["Jill"]="Can Dance"
dic["Jeff"]="Is affraid of heights."
print(dic)

"""Given the participant's score sheet for your University Sports Day, you are
required to find the runner-up-score. You have scores. Store them in a list and
find the score of the runner-up."""

def runner_up(scores):
   scores.sort(reverse=True)
   for i in scores:
      if i!=scores[0]:
        return i

a=[2,3,6,6,5]
print("The runnerup score is:",runner_up(a))

        
"""You have a record of n students. Each record containd the student's name,and
their percent marks in Maths,Physics and Chemistry. The marks can be floating
values.You are required to save the record in a dictionary data type. 

Student's name is the key.Maarks stored in a list is the values. The user enter
the student's name. Output the average percentage marks obtained by that student"""

def average_marks(stu_marks,name):
   a=stu_marks[name]
   sum=0
   n=len(a)
   for i in a:
      sum=sum+i
   return sum/n

lis={"Krishna":[67,68,69],"Arjun":[70,98,63],"Malika":[52,56,60]}
name=input("Enter name of the student: ")
ans=average_marks(lis,name)
print(f"The average marks of {name} is {ans}")

"""Given a string of n words, help Alex find out how many times his name appears in the string."""

def count_str(str1,str2):
    str1=str1.split(" ")
    cou=0
    for i in str1:
     if str2 in i or i==str2:
        cou=cou+1
    return cou

str1="Hi Alex WelcomeAlex Bye Alex."
str2="Alex"
ans=count_str(str1,str2)
print("The result is ",ans)

"""Write a program to create a list of 5 integers and display
the list items.Access individual elements through index. """

l1=[1,2,3,4,5]
for i in range(len(l1)):
   print(l1[i])

"""Write a program to append a new item to the end of the list"""

l2=[1,2,3,4]
l2.append(5)
print(l2)

"""Write a program to reverse the order of the items in the list"""

l3=[5,4,3,2,1]
l3.reverse()
print(l3)

"""Write a program to print the number of occurrences of a specified element in a list."""
l4=[4,4,3,2,4,1,2]
c=int(input("Enter a number to count: "))
b=l4.count(c)
print(f"The number {c} occurr {b} times")
      
"""Write a program to append the items of list1 to list2 in the front"""
l5=[4,5,6]
l6=[1,2,3]
l5=l6+l5
print(l5)
   
"""Write a program to remove the item from a specified index in a list"""
l7=[1,2,3,4,5]
l7.pop(2)
print(l7)

"""Write a program to insert a new item before the element in an existing list."""

l8=[1,3,4,5]
l8.insert(1,2)
print(l8)

"""Write a program to remove the  first occurrence of  a specified element in a list"""

l9=[1,4,3,4,5,6,4]
g=int(input("Enter the element you want to remove: "))
if g in l9:
   l9.remove(g)
print(l9)

"""Write a program to add a key and value to a dictionary."""

dict={0:10,1:20}
print(dict)
dict[2]=30
print(dict)

"""Write a program to concatenate the folloeing dictionaries to create a new one"""

dict1={1:10,2:20}
dict2={3:30,4:40}
dict3={5:50,6:60}

result={**dict1,**dict2,**dict3}
print(result)

"""Write a program to check if a given key already exists in a dictionary. """

dict4={1:10,2:20,3:30,4:40,5:50,6:60}
k=int(input("Enter a key you want to check: "))
key_list=list(dict4.keys())
if k in key_list:
   print(f"The key {k} is present.")
else:
   print(f"The key {k} is not present.")

""" Write a program to iterate over a dictionary using for loop """

dict5={1:10,2:20,3:30,4:40,5:50,6:60}
for i in dict5:
   print(i,end=" ")
print()
for j in dict5:
   print(dict5[j],end=" ")
print()
for k in dict5:
   print(k,":",dict5[k])


"""Write a program to prepare a dictionary where the keys are numbers between
1 and 15 (both included) and the values are square of the keys."""

dict6={}
for i in range(1,16):
     dict6[i]=i*i
print(dict6)

"""Write a program to sum all the values in a dictionary,
considering the values will be of int type."""

dict7={'a':1,'b':2,'c':3,'d':4}
sum1=0
for i in dict7:
   sum1=sum1+dict7[i]
print(sum1)

"""Write a program to print the 4th element from first and 4th element from last in a tuple."""

a=(1,2,3,4,5,6,7)
if len(a)>4:
   b=int(input("Enter the place or element"))
   print(a[b-1],a[-b])
else:
   print("The tuple doesn't have enough elements.")

"""Write a program to check whether an element exists in a tuple or not."""
tup1=(1,2,3,4,5,6,6,7,23,4)
a1=int(input("Enter a number you want to check: "))
for i in tup1:
   if a1==i:
      print(f"The number {a1} exist")
      break
   else:
      print(f"The number {a1} not exist")

"""Write a program to convert a list into a tuple."""
lis7=(1,2,3,4,5,5,3)
lis7=tuple(lis7)
print(type(lis7))

"""Write a program to find the index of an item in a tuple."""

tup3=(1,2,3,4,5,5,3)
a2=int(input("Enter the number you want to check: "))
if a2 in tup3:
   print(tup3.index(a2))

"""Write a program to replace last value of tuples in a list to 100"""
list8=[(10,20,30),(40,50,60),(70,80,90)]
list9=[]
for i in list8:
   list9.append(list(i))
for i in list9:
   i[-1]=100
print(list9)

"""Write a program to remove a given item from the set. """

set1={1,2,34,5,23}
a3=int(input("Enter the number you want to remove: "))
if a3 in set1:
   set1.remove(2)
   print(set1)
else:
   print("The element is not in the set")

"""Write a program to create an intersection of sets."""

set2={1,2,34,5,6,323,90}
set3={34,5,6,2,80,70}
print(set2.intersection(set3))


"""Write a program to create an union of sets."""

set2={1,2,34,5,6,323,90}
set3={34,5,6,2,80,70}
print(set2.union(set3))

"""Write a program to find the maximum and minimum value in the set"""

set2={1,2,34,5,6,323,90}
print("The maximum value=",max(set2))
print("The minmum value=",min(set2))

"""Write a program to count the number of upper and lower case letters in a string."""

str5="Hello World"
up=0
lo=0
for i in str5:
   if i.isupper():
      up=up+1
   else:
      lo=lo+1
print(f"The uppercase letters are {up} and lower case letters are {lo}.")


"""Write a program that will checck whether a given string is palindrome or not."""
def is_palindrome(str6):
   sta=0
   end=len(str6)-1
   while sta<end:
      if str6[sta]!=str6[end]:
         return False
      sta=sta+1
      end=end-1
   return True

str6=input("Enter a string=")
res=is_palindrome(str6)
print(f"The given string is palindrome: {res}")

"""Given a string, return a new string made of n copies of the first 2
   chars of the original string where n is the length of the string. The 
   string length will be >=2. If the input is Wipro then output sholud be
   WiWiWiWiWi."""

str7=input("Enter a string: ")
n=len(str7)
print(str7[0:2]*n)

"""Given a string , if the first or last character is 'x' , return 
the string without those 'x' character, else return the string unchanged.
If the input is "xHix" ,then output is "Hi" """

str8=input("Enter a string: ")
if str8[0]=='x' and str8[-1]=='x':
   print(str8[1:-1])
else:
   print(str8)

"""Given a string and an integer n, return a string made of n repetitions of the last n characters of the string.
 You may assume that n is between 0 and the length of the string inclusive. 
 For example if the inputs are “Wipro” and 3, then the output should be “propropro”."""

def last_char(str9,f):
   return (str9[-(f):]*f)
str9=input("Enter a string: ")
f=int(input("Enter a number beyween 0 and len of str9: "))
res=last_char(str9,f)
print(res)
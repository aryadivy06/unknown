"""Your friend has sent you a text file containing n lines. He sent a secret message with it, which tells you the place and time where you have to go and meet him.

He challenges you to find it out without seeing the content of the file. He has given hints to find it. Let's surprise him by breaking the challenge with our python code.

Hints to find the secret message:

1. The number of lines in the file tells you the meeting time.

Note: 1<= number of lines <= 24

If the number of lines is exceeding 12, you need to convert it to 12 hour

format. For example,

If the number of lines is 15, then the meeting time is 3 PM.

If the number of lines is 10, then the meeting time is 10 AM.

2. The word appearing for the maximum number of times tells you the meeting place.

Note: Meeting place will be a street name."""

def get_meeting_time(data_list):
    if len(data_list)>12:
       print("Meeting time is ",len(data_list)-12,"PM")
    else:
       print("Meeting time is",len(data_list),"AM")

def get_meeting_place(dic1):
    most_time=max(dic1,key=dic1.get)
    return most_time

with open("io.txt",'r') as file:
    text=file.read().lower()
    words=text.split()
    stop_words = ["the", "on", "of", "is", "a", "an", ","]
    dic1={}
    for word in words:
        if word not in stop_words:
            if word not in dic1:
                dic1[word] = 1
            else:
                dic1[word] += 1

with open("io.txt", 'r') as file:
    data_list = [line.strip() for line in file]

get_meeting_time(data_list)
res=get_meeting_place(dic1)
print("The place of meeting is:",res,"street")



"""Write a program to read the entire content from a txt file and display it to the user."""

with open("io.txt",'r') as file:
    text=file.read()

print(text)

"""Write a program to read first n lines from a txt file. Get n as user input."""

def read_n_lines(n):
    with open("io.txt",'r') as file:
          for i in range(n):
              n_lines=file.readline()
              if n_lines == "":
                    print("File has fewer than", n, "lines.")
                    break
              print(n_lines.strip()) 
m=int(input("Enter the number: "))
read_n_lines(m)

""" Write a program to accept input from user and append it to a txt file."""

wor=input("Enter the string=")
with open("test.txt",'a') as file1:
    file1.write(wor)

""" Write a program to read contents from a txt file line by line and store each line into a list"""

with open("io.txt",'r') as file2:
    lines=[line.strip() for line in file2]
    print(lines)

"""Write a program to find the longest word from the txt file contents, assuming that the file will have only one longest word in it."""

def longest_word(dic2):
    return max(dic2,key=len)

with open("test.txt",'r') as file:
    text=file.read().lower()
    words=text.split()
    dic2={}
    for word in words:
        if word not in dic2:
            dic2[word] = len(word)

o=longest_word(dic2)
print(o)

"""Write a program to count the frequency of a user entered word in a txt file."""

def frequency_word(str3):
    with open("io.txt",'r') as file5:
        text1=file5.read().lower()
        words1=text1.split()
        count=0
        for word in words1:
                if str3==word:
                    count =count+ 1
    return count

str3=input("Enter the string=")
re2=frequency_word(str3)
print(re2)
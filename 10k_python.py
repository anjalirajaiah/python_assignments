#patterns
#square
n=int(input())
for i in range(1,n+1):
    sum=""
    for j in range(1,n+1):
        sum=sum+"* "
    print(sum)
#rectangle
n=int(input())
for i in range(1,n+1):
    sum=""
    for j in range(1,n*2+1):
        sum=sum+"* "
    print(sum)
#right angled triangle
n=int(input())
for i in range(1,n+1):
    sum=""
    for j in range(1,i):
        sum=sum+"* "
    print(sum)
    
#inverse right angle triangle
n=int(input())
for i in range(1,n+1):
    sum=""
    for j in range(1,n-i+2):
        sum=sum+"* "
    print(sum)

#print numbers 1-100
for i in range(1,101):
    print(i)
#print even numbers
for i in range(1,101):
    if i%2==0:
        print(i)
#sum of numbers 1-100

sum=0
for i in range(1,101):
    sum=sum+i
print(sum)
#reverse a number
n=int(input())
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10
print(rev)
#check palindrome number
n=int(input())
original=n
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10
if rev==original:
    print("yes")
else:
    print("no")
#count digits
n=int(input())
count=0
if n==0:
    count=1
while n>0:
    n=n//10
    count+=1
print(count)
#right angled triangle
n=int(input())
for i in range(1,n+1):
    sum=""
    for j in range(1,i+1):
        sum=sum+"* "
    print(sum)
#pattern of 1234
n=4
for i in range(1,n+1):
    sum=0
    for j in range(1,i+1):
        sum=sum*10+i
    print(sum)
#pattern of 1234
n=4
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()
n=4
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end="")
        num+=1
    print()
n=4
for i in range(1,n+1):
    for j in range(i,0,-1):
        print(j,end="")
        
    print()

#armstrong number
n=int(input())
temp=n
digits=len(str(n))
num=0
while temp>0:
    digit=temp%10
    num+=digit**digits
    temp=temp//10
if num==n:
    print("yes")
else:
    print("no")

#frequency of digits
n=input()
freq={}
for digit in n:
    if digit in freq:
        freq[digit]+=1
    else:
        freq[digit]=1
print(freq)
    
#find largest digit in a number
n=int(input())
largest=0
while n>0:
    digit=n%10
    if digit>largest:
        largest=digit
    n=n//10
print(largest)

#check if a number is prime
n=int(input())
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count==2:
    print("YES")
else:
    print("NO")

#sum of digits until digit becomes single
n=int(input())
while n>9:
    sum=0
    while n>0:
        sum+=n%10
        n=n//10
    n=sum
print(n)
n=int(input())
total=0
while n>0:
    n=n//10
    total+=n%10
if total==n:
    print("YES")
else:
    print("NO")
#second largest number
n=int(input())
largest=0
second=0
while n>0:
    digit=n%10
    if digit>largest:
        largest=digit
    elif digit>second and digit<largest:
        second=digit
    n=n//10
print(second)
n=4
for i in range(1,n+1):
    for j in range(1,i,+1):
        print(j,end="")
    print()
#check if a number is a strong number
n = int(input())
original = n
total = 0

while n > 0:
    digit = n % 10

    # find factorial of digit

    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    total = total + fact
    n = n // 10

# check condition
if total == original:
    print("Strong number")
else:
    print("Not a strong number")
#smallest digit in a number
n=int(input())
small=n
while n>0:
    digit=n%10
    if digit<small:
        small=digit
    n=n//10
print(small)
name="anjali"
ch="a"
count=0
for i in range(0,len(name)):
    if name[i]==ch:
        count+=1
print(count)
name="dheeraj"
vowels="aeiou"
v=0
c=0
for i in range(0,len(name)):
    if name[i] in vowels:
        v+=1
    else:
        c+=1
print(v)
print(c)'''
#
'''name=input().lower()
ch=input().lower()
count=0
for i in range(0,len(name)):
    if name[i]==ch:
        count+=1
print(count)
#
'''name=input().lower()
vowels="aeiou"
v=0
c=0
d=0
for i in range(0,len(name)):
    if name[i].isalpha():
        if name[i] in vowels:
            v+=1
        else:
            c+=1
    else:
        d+=1
print(v)
print(c)
print(d)
#Guessing the  random number
import random
rand_num=random.randint(1,100)
count=0

while True:
    num=int(input("Guess a number: "))
    if num<rand_num:
        print("Your guess is too low")
        count+=1
    elif num>rand_num:
        print("Your guess is too high")
        count+=1
    else:
        print("Your guess is correct!!!")
        break
    
print("Number of Guesses:",count)


#finding num of notes
amount=728
a=amount//100
b=amount-(a*100)
c=b//50
d=b-(c*50)
e=d//20
f=d-(e*20)
print("num of 100 notes:",a)
print("num of 50 notes:",c)
print("num of 20 notes:",e)
print("remaining change:",f)
#convert seconds into hours minutes and seconds
n=int(input("Enter num of seconds:"))
hrc=n//3600
rem=n-(hrc*3600)
mnc=rem//60
sec=rem-(mnc*60)
print(hrc,"hours:",mnc,"mnc:",sec,"sec")
#area of a square (a*a)
side=4
print("Area of square=",side*side)
#area of rectangle (l*b)
l=int(input())
b=int(input())
print("Area of rectangle=",l*b)
#area of triangle (1/2)*base*height
b=int(input())
h=int(input())
print("area of triangle",(1/2)*b*h)
#perimeter of square (4*side)
side=int(input())
print("Perimeter of square",4*side)
#perimeter of rectangle
length=int(input())
breadth=int(input())
print("Perimeter of rectangle",2*(length+breadth))
#perimeter of a triangle (side1+side2+side3)
side1=int(input())
side2=int(input())
side3=int(input())
print("Perimeter of a triangle",side1+side2+side3)
#break amount into 1000's 500's nd remaining change
amount=int(input())
a=amount//1000 #3
b=amount-(a*1000) #700
c=b//500 #1
d=b-(c*500) #200
print("Thousands=",a)
print("Five hundreds=",c)
print("remaining=",d)
#sum of marks
maths=int(input("Enter the marks of maths:"))
physics=int(input("Enter the marks in Physics:"))
chemistry=int(input("Enter the marks in chemistry:"))
total=maths+physics+chemistry
avg=total/3
print(total)
print(avg)






















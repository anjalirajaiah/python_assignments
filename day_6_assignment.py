#Print Even or Odd
n=6
if n%2==0:
    print("even")
else:
    print("odd")
# Print Positive, Negative or Zero
n=5
if n>0:
    print('positive')
elif n<0:
    print('negative')
else:
    print('neutral')
# Biggest Among Two Numbers
a=5
b=10
if a>b:
    print(a)
else:
    print(b)
# Smallest Among Two Numbers
a=5
b=10
if a<b:
    print(a)
else:
    print(b)
#Biggest Among Three Numbers
a=10
b=20
c=15
if a>b:
    if a>c:
        print(a)
    else:
        print(c)
else:
    if b>c:
        print(b)
    else:
        print(c)
#. Smallest Among Three Numbers

a=10
b=20
c=15
if a<b:
    if a<c:
        print(a)
    else:
        print(c)
else:
    if b<c:
        print(b)
    else:
        print(c)
#Biggest Among Four Numbers
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
d=int(input("Enter a number:"))
print("biggest number")
if a>b:
    if a>c:
        if a>d:
            print(a)
        else:
            print(d)
    else:
        if c>d:
            print(c)
        else:
            print(d)
else:
    if b>c:
        if b>d:
            print(b)
        else:
            print(d)
    else:
        if c>d:
            print(c)
        else:
            print(d)

#Smallest Among Four Numbers
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
d=int(input("Enter a number:"))
print("Smallest number")

if a<b:
    if a<c:
        if a<d:
            print(a)
        else:
            print(d)
    else:
        if c>d:
            print(c)
        else:
            print(d)
else:
    if b<c:
        if b<d:
            print(b)
        else:
            print(d)
    else:
        if c<d:
            print(c)
        else:
            print(d)



















































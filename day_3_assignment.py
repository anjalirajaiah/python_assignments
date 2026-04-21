#convert seconds into hours minutes and seconds
n=int(input("Enter num of seconds:"))
hrc=n//3600
rem=n-(hrc*3600)
mnc=rem//60
sec=rem-(mnc*60)
print(hrc,"hours:",mnc,"mnc:",sec,"sec")
#area of a square (a*a)
side=4
area=side*side
print("Area of square=",area)
#area of rectangle (l*b)
l=int(input())
b=int(input())
area=l*b)
print("Area of rectangle=",area)
#area of triangle (1/2)*base*height
b=int(input())
h=int(input())
area=(1/2)*b*h
print("area of triangle",area)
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
n=[maths,physics,chemistry]
total=maths+physics+chemistry
avg=total/len(n)
print(total)
print(avg)

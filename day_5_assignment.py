#First half of the string
name="Python"
print(name[:len(name)//2])
#SSecond half of a string
print(name[len(name)//2:])
#first 3 characters of the programming
n="programming"
print(n[:3])
# Remove First and Last Character
print(n[1:-1])
#Reverse String
print(name[::-1])
#Even Index Characters
print(n[::2])
#Odd Index Characters
print(n[1::2])
#. Reverse with Step 2
print(n[::-2])
# Middle 3 Characters
num="abcdefg"
print(num[(len(num)//2)-1:(len(num)//2+2):])
print("--------------------------------")
#. Mask All Except Last 4
n="12345678"
print("*"*(len(n)-4)+n[-4:])
# Mask First Half
n="python"
print(("*"*(len(n)//2))+n[len(n)//2:])
#Show Only First & Last Character
print(n[0]+"*"*(len(n)-2)+n[-1])
#. Replace Middle with *
m="abcdef"
print(m[0]+"*"*(len(m)-2)+m[-1])
#Email Masking
mail="abcde@gmail.com"
print(mail[:2]+"*"*(len(mail)-12)+mail[-10:])

print("--------------------------------")

#Swap First Half & Second Half
n="python"
print(n[len(n)//2:]+n[:len(n)//2])
#Remove Last 2 Characters
print(n[:-2])
# Every 3rd Character
name="programming"
print(name[::3])
#Reverse First Half Only
print(n[(len(n)//2)-1:-7:-1]+n[(len(n)//2):])
#Reverse Second Half Only
print(n[:(len(n)//2)]+n[:(len(n)//2)-1:-1])
































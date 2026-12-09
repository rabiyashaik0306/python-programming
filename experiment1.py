num1=9
num2=14
num3=12
#to take three numbers from user
#num 1=float(input("enter first number:"))
#num 2=float(input("enter second number:"))
#num 3=float(input("enter third number:"))
if(num1>=num2)and(num1>=num3):
    largest=num1
elif(num2>=num1)and(num2>=num3):
    largest=num2
else:
    largest=num3
print("the largest number is",largest)

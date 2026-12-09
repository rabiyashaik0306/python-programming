a=7
b=2
print('sum:',a+b)
print('subtraction:',a-b)
print('Multiplication:',a*b)
print('division:',a/b)
print('floordivision:',a//b)
print('modulo:','a%b')
print('power:',a**b)

a=5
b=2
print('a==b',a==b)
print('a!=b=',a!=b)
print('a>b=',a>b)
print('a<b=',a<b)
print('a>=b=',a>=b)
print('a<=b=',a<=b)

a=10
b=5
a+=b
print(a)

print(True and True)
print(True and False)
print(True or False)
print(not True)

a=5
b=3
result=a&b
print(result)

a=5
b=3
result=a/b
print(result)

a=5
b=3
result=a^b
print(result)

a=5
result=~a
print(result)

a=5
result=a>>2
print(result)

a,b=10,20
min=a if a<b else b
print(min)

li=[1,2,3,4,5]
print(1 in li)
print(7 in li)
print(1 not in li)
print(7 not in li)
s1='allinpython'
print('a'in s1)
print('a' not in s1)

x1=5
y1=5
x2='Hello'
y2='Hello'
x3=[1,2,3]
y3=[1,2,3]
print(x1 is not y1)
print(x2 is y2)
print(x3 is y3)

a=10
b=20
c=a
print(a is not b)
print(a is c)

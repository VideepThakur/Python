Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l = eval(input())
[1,2,3,4,2.3,4.3,"code",[1,2],(1,2)]
l
[1, 2, 3, 4, 2.3, 4.3, 'code', [1, 2], (1, 2)]
l = eval(input())
(1,2,3)
l
(1, 2, 3)
l = eval(input())
{1,2,3}
l
{1, 2, 3}
l = eval(input())
{1:2,2:3,3:4}
l
{1: 2, 2: 3, 3: 4}
l = eval(input())
True
l
True
[a,b] = [1,2]
a
1
b
2
a,b = [1,2,3]
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a,b = [1,2,3]
ValueError: too many values to unpack (expected 2, got 3)
a,b = (1,2)
a
1
b

x,y,z = map(int,input().split())
1 2 3
x
1
y
2
z
3
x,y,z = list(map(int,input().split()))
10 12 15
email, password = input().split()
no@gmail.com chai
email
'no@gmail.com'
password
'chai'
pro1, pro2, pro3 = list(map(float,input().split()))
99.85 87.27 79.86
pro1
99.85
pro2
87.27
pro3
79.86
a = 10
b= 12.3
c = "Codegnan"
a
10
b
12.3
c
'Codegnan'

print(a,b,c)
10 12.3 Codegnan
print(a,b,c,sep="") #NO SPACE
1012.3Codegnan
print(a,b,c,sep="@")
10@12.3@Codegnan
print(a,b,c,end="\n\n")
10 12.3 Codegnan

print(a,b,c,end="@")
10 12.3 Codegnan@


print("a: "+a+"b: "+"c: "+c)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    print("a: "+a+"b: "+"c: "+c)
TypeError: can only concatenate str (not "int") to str
print("a: ",a,"b: ","c: ",c)
a:  10 b:  c:  Codegnan
print("a:",a,"b:","c:",c)
a: 10 b: c: Codegnan
print(f'a={a} b={b} c={c})
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f'a={a} b={b} c={c}')
      
a=10 b=12.3 c=Codegnan
print(f'a value is {a}')
      
a value is 10
print('a=%d b=%f c=%a'%(a,b,c))
      
a=10 b=12.300000 c='Codegnan'
print('a={} b={} c={}'.format(a,b,c))
      
a=10 b=12.3 c=Codegnan
print('a={} b={} c={}'.format(b,a,c))
      
a=12.3 b=10 c=Codegnan
print('a={0} b={1} c={2}'.format(a,b,c))
      
a=10 b=12.3 c=Codegnan
print('a={2} b={1} c={0}'.format(a,b,c))
      
a=Codegnan b=12.3 c=10
s = "" #EMPTY STRING
      
type(s)
      
<class 'str'>
s = "Coden"
      
s
      
'Coden'
c = "Python"
      
c
      
'Python'
'Python'
      
'Python'

c = "py"
      
c = c+"on"
      
c
...       
'pyon'
>>> id(c)
...       
1552106676768
>>> c = "Pyhton"
...       
>>> id(c)
...       
1552106679408
>>> [DEBUG ON]
>>> [DEBUG OFF]
>>> [DEBUG ON]
>>> [DEBUG OFF]
>>> id(c)
...       
1552106679408
>>> 
========================================= RESTART: Shell ========================================
>>> print(c)
...       
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    print(c)
NameError: name 'c' is not defined
>>> c = "py"
...       
>>> id(c)


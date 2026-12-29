Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Membership Operators
#str list tuple set dict
s = 'python programming'
'python' in s
True
'm' in s
True
'z' in s
False
'y' not in s
False
'b' not in s
True

l = [1,2,3,4]
4 in l
True
5 in l
False
5 not in l
True
1 in l
True
t = (10,20,30,40)
40 in t
True
50 not in t
True
s = {1,2,3}
3 in s
True
5 not in s
True
d = {1:20,2:20,3:30,4:40}
1 in d
True
20 in d
False
4 in d
True
40 in d
False
3 not in d
False
5 not in d
True
c = 'code'
'o' in c
True
l = [1,2,3,4,5]
m = [1,2,3,4,5]
l==m
True
l is m
False
id(l)
2593406568512
id(m)
2593407058816
n = l
n
[1, 2, 3, 4, 5]
l == n
True
l is n
True
id(l)
2593406568512
id(n)
2593406568512
l.append(1)
n
[1, 2, 3, 4, 5, 1]
l
[1, 2, 3, 4, 5, 1]
l is not m
True
l is not n
False
#BITWISE OPERATORS
# & | ^ << >> ~
8&9
8
12&13
12
8 | 9
9
7 | 14
15
7 ^ 14 #Exclusive OR
9
2<<4
32
#10 -> 10 0000
32>>2
8
1~
SyntaxError: invalid syntax
~1
-2
~7
-8
~-34
33
15
15

#Input Formatting
#int str float tuple set dict bool
a = int(input())
56
a
56
s = input()
ds
s
'ds'
f = float(input())
56
f
56.0
name = input()
santa bhai
name
'santa bhai'
name = input('Aapki tareef: ')
Aapki tareef: Santa Bhai
name
'Santa Bhai'
mark = int(input("Enter ur score:  "))
Enter ur score:  50
mark
50
type(mark)
<class 'int'>
price = float(input("Enter Price: "))
Enter Price: 56.58
price
56.58
tyoe(price)
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    tyoe(price)
NameError: name 'tyoe' is not defined. Did you mean: 'type'?
type(price)
<class 'float'>
names = list(input())
a 
names
['a', ' ']
names = list(input())
a b c d e
names
['a', ' ', 'b', ' ', 'c', ' ', 'd', ' ', 'e']
>>> 
>>> names.clear()
>>> names = input().split()
a b c d
>>> names
['a', 'b', 'c', 'd']
>>> names = input().split(",")
t,u,v,w
>>> names
['t', 'u', 'v', 'w']
>>> marks = input().split()
1 2 3 4 5 6
>>> marks
['1', '2', '3', '4', '5', '6']
>>> map(int,input().split())
6 7 8 89
<map object at 0x0000025BD32B7F00>
>>> marks = list(map(int, input().split()))
1 20 30 40 60
>>> marks
[1, 20, 30, 40, 60]
>>> prices = list(map(float, input().split()))
99.23 54.23 85.26 78.35 50
>>> prices
[99.23, 54.23, 85.26, 78.35, 50.0]
>>> prices = tuple(map(float, input().split()))
52 46 78 96.3
>>> prices
(52.0, 46.0, 78.0, 96.3)

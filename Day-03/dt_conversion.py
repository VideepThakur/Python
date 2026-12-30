Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=10
a
10
type(a)
<class 'int'>
float(a)
10.0
bool(a)
True
double(a)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    double(a)
NameError: name 'double' is not defined
list(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
list(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
complex(a)
(10+0j)
str(a)
'10'
tuple(a)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
b = 10.43
b
10.43
type(b)
<class 'float'>
int(b)
10
str(b)
'10.43'
list(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
bool(b)
True
complex(b)
(10.43+0j)
c = 3=4j
SyntaxError: cannot assign to literal
c = 3 + 4j
c
(3+4j)
type(c)
<class 'complex'>
int(c)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
l = [1,2,3,4,5]
l
[1, 2, 3, 4, 5]
type(l)
<class 'list'>
int(l)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
str(l)
'[1, 2, 3, 4, 5]'
tuple(l)
(1, 2, 3, 4, 5)
set(l)
{1, 2, 3, 4, 5}
bool(l)
True
s = {1,2,3,3,4,5,5}
s
{1, 2, 3, 4, 5}
type(s)
<class 'set'>
int(s)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
list(s)
[1, 2, 3, 4, 5]
dict(s)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    dict(s)
TypeError: object is not iterable
Cannot convert dictionary update sequence element #0 to a sequence
s1 = 'codegnan'
s1
'codegnan'
list(s1)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
s2 = '1234'
int(s2)
1234
float(s2)
1234.0
complex(s2)
(1234+0j)
t = (1,2,3,4,5)
list(t)
[1, 2, 3, 4, 5]
set(t)
{1, 2, 3, 4, 5}
int(t)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
str(t)
'(1, 2, 3, 4, 5)'
myvar = 10
MYVAR = 10
my_var = 10
my_var123=10
my var = 10
SyntaxError: invalid syntax
my.var = 10
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    my.var = 10
NameError: name 'my' is not defined
m = 10
M = 10
- = 10
SyntaxError: invalid syntax
_=10
1 = 10
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
m = 10
M = 10
M = 20
M
20
m == M
False
if = 10
SyntaxError: invalid syntax
my@var=10
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
# + - * / // %
a = 10
b = 5
a+b
15
a-b
5
a*b
50
a/b
2.0
a%b
0
a//b
2
b = 5
a**b
100000
9**9
387420489
9**2
81
# < > <= >= == !=
a<b
False
a>b
True
a<=b
False
a>=b
True
 a== b
 
SyntaxError: unexpected indent
a==b
False
a!=b
True
a = 10
b = 2-
SyntaxError: invalid syntax
b = 20
c = 0
a=b=c=10
a
10
b

v
Traceback (most recent call last):
  File "<pyshell#99>", line 1, in <module>
    v
NameError: name 'v' is not defined
b
10
v
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    v
NameError: name 'v' is not defined
c
10
a,b,c = 10,20,30
a
10
b

b
20
c
30
#swap
a,b = b,a
a
20
b
10
a=a+10
a+=10
a
40
b=b+10
b
20
b+=10
b
30
a/=2
a
20.0
>>> a*=4
>>> a
80.0
>>> a**0.5
8.94427190999916
>>> int(a)
80
>>> a+=11
>>> a
91.0
>>> a-=10
>>> a
81.0
>>> a**=0.5
>>> a
9.0
>>> #Logical Operators, and or not
>>> a%2==0 and a<20
False
>>> a%2!=0 and a<20
True
>>> a%2==0 or a<20
True
>>> a%2==0 not a<20
SyntaxError: invalid syntax
>>> not a%2==0
True

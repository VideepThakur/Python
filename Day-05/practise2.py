Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l = [1,2,3]
l.append(4)
l
[1, 2, 3, 4]
id(l)
1573510573952
l.append(10)
l
[1, 2, 3, 4, 10]
id(l)
1573510573952
a = "hello"
b = "world"
a+b
'helloworld'
a*2
'hellohello'
a*10
'hellohellohellohellohellohellohellohellohellohello'
"*"*20
'********************'
a
'hello'
"o" in a
True
'z' not in a
True
c = "Python"
for i in range(0,len(c)):
    print(i,c[i])

    
0 P
1 y
2 t
3 h
4 o
5 n
for i in range(0,len(c)):
    print(i,c[i],end=" ")

    
0 P 1 y 2 t 3 h 4 o 5 n 
for i in range(0,len(c)):
    print(i,c[i],end="|")

...     
0 P|1 y|2 t|3 h|4 o|5 n|
>>> c[1]
'y'
>>> c[5]
'n'
>>> c[-4]
't'
>>> c[-1]
'n'
>>> 
>>> 
>>> c = 'python java c c++'
>>> #[start:stop+1:step] => [0:n:1]
>>> c[0:6]
'python'
>>> c[7:11]
'java'
>>> c[12]
'c'
>>> c[14:17]
'c++'
>>> c[0:6:2]
'pto'
>>> c[0:6:1]
'python'
>>> c[::-1]
'++c c avaj nohtyp'
>>> c[-1:-4:-1]
'++c'

Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s = "Python PRogramming"
len(s)
18
ord('p')
112
ord('o')
111
ord(1)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    ord(1)
TypeError: ord() expected string of length 1, but int found
ord('l')
108
ord('17')
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    ord('17')
TypeError: ord() expected a character, but string of length 2 found
ord('17')
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    ord('17')
TypeError: ord() expected a character, but string of length 2 found
ord('7')
55
chr(112)
'p'
chr(100)
'd'
sorted(s)
[' ', 'P', 'P', 'R', 'a', 'g', 'g', 'h', 'i', 'm', 'm', 'n', 'n', 'o', 'o', 'r', 't', 'y']
max(s)
'y'
min(s)
' '

#CASE CONVERSION

s = 'PyhtoN ProGramming'
s
'PyhtoN ProGramming'
s.upper()
'PYHTON PROGRAMMING'
s.lower()
'pyhton programming'
s.captalize()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    s.captalize()
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
s.capitalize()
'Pyhton programming'
s.title()
'Pyhton Programming'
s.swapcase()
'pYHTOn pROgRAMMING'
s.casefold()
'pyhton programming'
("Straße").casefold()
'strasse'


s
'PyhtoN ProGramming'
s.center(50,'-')
'----------------PyhtoN ProGramming----------------'
s.center(,'*')
SyntaxError: invalid syntax
s.center(50,'*')

'****************PyhtoN ProGramming****************'
s.ljust(30,'.')
'PyhtoN ProGramming............'
s.rjust(30,'.')
'............PyhtoN ProGramming'
s.rjust(30,' ')
'            PyhtoN ProGramming'
'12'.zfill(3)
'012'
'124'.zfill(5)
'00124'
'123'.zfill(3)
'123'
s.find('P')
0
s.find('a')
12
s.find('g')
17
s.find('z')
-1
s.rfind('P')
7
s.index('P')
0
s.rindex('P')
7
s.index('z')
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    s.index('z')
ValueError: substring not found
s.count('P')
2
s.count('o')
2
s.count('i')
1
s = "     python programming     "
s.lstrip()
'python programming     '
s.rstrip()
'     python programming'
s = 'python programming')
SyntaxError: unmatched ')'
s = 'python programming'
s.replace('o','*')
'pyth*n pr*gramming'
s.replace('m','2,)
          
SyntaxError: unterminated string literal (detected at line 1)
s.replace('m',2,)
          
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    s.replace('m',2,)
TypeError: replace() argument 2 must be str, not int
s.replace('m','2')
          
'python progra22ing'
s.replace("python","java")
          
'java programming'
s.maketrans('aeiou','12345')
          
{97: 49, 101: 50, 105: 51, 111: 52, 117: 53}
s.translate(s.maketrans('aeiou','12345'))
          
'pyth4n pr4gr1mm3ng'

s = 'cafe🤣'
          
s.encode()
          
b'cafe\xf0\x9f\xa4\xa3'
s.decode()
          
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    s.decode()
AttributeError: 'str' object has no attribute 'decode'. Did you mean: 'encode'?
b'cafe\xf0\x9f\xa4\xa3'.decode()
          
'cafe🤣'
'cafe🤣'
          
'cafe🤣'

s = 'java,c,c++,pyhton,mysql'
          
s.split(',')
          
['java', 'c', 'c++', 'pyhton', 'mysql']
s.split(',',2)
          
['java', 'c', 'c++,pyhton,mysql']
s.rsplit(',',2)
          
['java,c,c++', 'pyhton', 'mysql']
p = ""multi
          
SyntaxError: invalid syntax
p = ""multi
          
SyntaxError: invalid syntax
p = "multi
          
SyntaxError: unterminated string literal (detected at line 1)
p = "mutli
          
SyntaxError: unterminated string literal (detected at line 1)
p = """multi
line command"""
          
p.splitlines()
          
['multi', 'line command']
l = ['java','c','c++', 'python', 'mysql']
          
" ".join(l)
          
'java c c++ python mysql'
"-".koin(l)
          
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    "-".koin(l)
AttributeError: 'str' object has no attribute 'koin'. Did you mean: 'join'?
"-".join(l)
          
'java-c-c++-python-mysql'
s.partition(,)
          
SyntaxError: invalid syntax
s.partition(',')
          
('java', ',', 'c,c++,pyhton,mysql')
s.rpartition(',')
          
('java,c,c++,pyhton', ',', 'mysql')
s.lpartition(',')
          
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    s.lpartition(',')
AttributeError: 'str' object has no attribute 'lpartition'. Did you mean: 'partition'?
s.partition('c')
          
('java,', 'c', ',c++,pyhton,mysql')
s.rpartition('c')
          
('java,c,', 'c', '++,pyhton,mysql')


#STRING TESTING METHODS
          
s = 'operators.py'
          
s.isupper()
          
False
s.islower()
          
True
s.startswith('op')
          
True
s.startswith('oq')
          
False
s.endswith('py')
...           
True
>>> s.endswith('chai')
...           
False
>>> s.istitle()
...           
False
>>> 'my_var'.isidentifier()
...           
True
>>> 'myvar@1'.isidentifier()
...           
False
>>> a = 12345
...           
>>> a.isnumeric()
...           
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    a.isnumeric()
AttributeError: 'int' object has no attribute 'isnumeric'
>>> a = '12345'
...           
>>> a.isnumeric()
...           
True
>>> a.isalpha()
...           
False

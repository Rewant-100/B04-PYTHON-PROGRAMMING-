Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Datatypes
a=1
type(a)
<class 'int'>
b=3.9
type(b)
<class 'float'>
c='ss'
type(c)
<class 'str'>
d="dd"
type(d)
<class 'str'>
e="""fish"""
type(e)
<class 'str'>
f=5-6j
g=5j+9
h=7j
type(f,g,h)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    type(f,g,h)
TypeError: type.__new__() argument 1 must be str, not complex
type(f)
<class 'complex'>
type(g)
<class 'complex'>
type(h)
<class 'complex'>
i=True
type(i)
<class 'bool'>
j=False
type(j)
<class 'bool'>
#datatype conversions
#datatype conversions



#datatype conversions



#datatype conversions
int(3)
3
int(33)
33
int()55
SyntaxError: invalid syntax
int(44)
44
float(4)
4.0
float(243)
243.0
float(33)
33.0
complex(4)
(4+0j)
complex(4,7)
(4+7j)
complex(6,6)
(6+6j)
bool(a)
True
bool(1)
True
bool(0)
False
>>> bool(b)
True
>>> int(True)
1
>>> int(0)
0
>>> int(False)
0
>>> float(True)
1.0
>>> float(False)
0.0
>>> complex
<class 'complex'>
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> str(h)
'7j'
>>> str(fere)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    str(fere)
NameError: name 'fere' is not defined
>>> str(rewant)
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    str(rewant)
NameError: name 'rewant' is not defined
>>> str("33")
'33'
>>> str(True)
'True'
>>> str(False)
'False'

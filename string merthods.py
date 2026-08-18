Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="hello"
len(a)
5
b="python course"
len(b)
13
c=""
len(c)
0
d=" "len(d)
SyntaxError: invalid syntax
d=" "
len(d)
1
e=" '
SyntaxError: unterminated string literal (detected at line 1)
len(e)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    len(e)
NameError: name 'e' is not defined
e=' '
len(e)
1
#count
#count()
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count(twinkle)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.count(twinkle)
NameError: name 'twinkle' is not defined
a.count("twinkle")
2
a.count("t")
5
a.count(" ")
3
a.count("l")
4
len(a)
27
#count: it is used to count the repeated words or characters in the given string
#find a string
a="python"
a[2]
't'
a.find("t")
2
a.find("n")
5
b="hello"
b.find("l")
2
#find a string: in find a string double characters or words cannot get number
b[2:4]
'll'
#escape sequences
#\n->new line
#\t->tab space
a="name\nmobileno\tmailid\ncity
SyntaxError: unterminated string literal (detected at line 1)
a="name\nmobileno\tmailid\ncity"
print(a)
name
mobileno	mailid
city
b="name:sai_umesh\nmobileno:6304842320\temailid:umeshsaai19@gmail.com\ncity:kurnool"
print(b)
name:sai_umesh
mobileno:6304842320	emailid:umeshsaai19@gmail.com
city:kurnool
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="csk rcb"
b.replace("rcb","srh")
'csk srh'
c="wait wait until you succeed'
SyntaxError: unterminated string literal (detected at line 1)
w
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    w
NameError: name 'w' is not defined

#upper()
a="hello'
SyntaxError: unterminated string literal (detected at line 1)
a="hello"
a.upper()
'HELLO'
#lower()
b="HI"
b.lower()
'hi'
#capitalize
c="codegnan"
c.capitalilze()
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    c.capitalilze()
AttributeError: 'str' object has no attribute 'capitalilze'. Did you mean: 'capitalize'?
a.capitalize()
'Hello'
d="i am in class"
d.capitalize()
'I am in class'
#title
v= "my name is sai umesh"
v.title()
'My Name Is Sai Umesh'
c="codegnan"
c.capitalize()
'Codegnan'
#rukes
#rules
a="python"
a.isalpha()
True
a.isdigit()
False
a.isupper()
False
a.islower()
True
b="DATA"
b.isupper()
True
b.islower()
False
c=(2345)
c.isdigit()
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    c.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
c="2345"
c.isdigit()
True
d="data science'
SyntaxError: unterminated string literal (detected at line 1)
d="data science"
d.isalpha
<built-in method isalpha of str object at 0x0000024D8A9B2030>
d.isalpha()
False
v="vignan123"
v.isalphanum()
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    v.isalphanum()
AttributeError: 'str' object has no attribute 'isalphanum'. Did you mean: 'isalnum'?
v.isalnum()
True
s="sai"
s.isalnum()
True
a='sai umesh'
a.startswith('s')
True
a.endswith('h')
True
a.startswith("s")
True
#concatention
a="sai"
b="umesh"
print(a+b)
saiumesh
print(a+""+b)
saiumesh
print(a+" "+b)
sai umesh
print((a+" "+b).title())
Sai Umesh
#strip
#strip()
#lstrip(),#rstrip()
a=' sai '
a.strip()
'sai'
a.lstrip()
'sai '
a.rstrip()
' sai'
b='     codegnan     '
b.lstrip()
'codegnan     '
b.rstrip()
'     codegnan'
#split()
a="sai umesh"
a.split()
['sai', 'umesh']
b='why am i learning python'
b.spplit()
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    b.spplit()
AttributeError: 'str' object has no attribute 'spplit'. Did you mean: 'split'?
b.split()
['why', 'am', 'i', 'learning', 'python']
#joint()
#join()
m='sai','umesh', '\\\

SyntaxError: unterminated string literal (detected at line 1)

m='sai,'umesh','kuruva'
SyntaxError: unterminated string literal (detected at line 1)
m='sai','umesh','kuruva'
''split(m)
SyntaxError: invalid syntax
''join(m)
SyntaxError: invalid syntax
>>> ""join(m)
SyntaxError: invalid syntax
>>> ''.join(m)
'saiumeshkuruva'
>>> ' '.join(m)
'sai umesh kuruva'
>>> ' '.join(m).title()
'Sai Umesh Kuruva'
>>> #formatting(): is adding additional data
>>> a= 34
>>> b= 90
>>> print(a+b)
124
>>> print('the sum is',a+b)
the sum is 124
>>> a=sai
Traceback (most recent call last):
  File "<pyshell#137>", line 1, in <module>
    a=sai
NameError: name 'sai' is not defined
>>> ba="sai"
>>> ab="umesh"
>>> print(ab+ba)
umeshsai
>>> print("my name is",ba+ab)
my name is saiumesh
>>> #format method
>>> a="vishnu"
>>> b="akarsh"
>>> print("hello {}{}".format(a,b))
hello vishnuakarsh
>>> print('hello {} hello{}'.format(a,b))
hello vishnu helloakarsh
>>> #fstring
>>> a="sweet"
>>> b="hot"
>>> print(f"items are{a}{b})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"items are{a}{b}")
...       
items aresweethot

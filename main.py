import math as m
1.
print("Salom Dunyo!")
2.
ism=input("Ismingizni kiriting")
print(f"Salom {ism}")
3.
son=int(input("Sonni kiriting"))
print(son*2)
4.
son2=int(input("1-sonni kiriting"))
son3=int(input("2-sonni kiriting"))
son4=int(input("3-sonni kiriting"))
print((son2+son3+son4)/3)
5.
k=int(input("Sonni kiriting"))
if k%2==0:
    print("Juft son")
else:
    print("Toq son")
6.
ism=input("ismingizni kiriting")
yosh=int(input("Yoshingizni kiriting"))
print(f"Ismi:{ism},yoshi:{yosh}")
7.
matn=input("Matnni kiriting")
print(len(matn))
8.
for i in range(1,6,1):
    print(f'Python {i}')
9.
print(1)
print(2)
print(3)
print(4)
print(5)
print(6)
print(7)
print(8)
print(9)
print(10)
10.
for i in range(1,101,1):
    print(f"{i}")
11.
son=int(input("Sonni kiriting"))
print(m.sqrt(son))
12.
a="Men Python o'rganyapman"
x=a.find("Python")
print(x)
13.
print("1","2","3","4","5",sep=",")
14.
print("Hello",end=" ")
print("World!")
15.
son1=int(input("1-sonni kiriting"))
son2=int(input("2-sonni kiriting"))
print(son1+son2)
16.
list1=[1,2,3,4,5]
print(list1)
17.
b2="Hello World"
print(b2[1:-1])
18.
a=" Hello "
x=a.strip()
print(x)
19.
x="Python"
y=x.replace("o","a")
print(y)
20.
son2=int(input("Sonni kiriting"))
if son2>0:
    print("Musbat son")
elif son2<0:
    print("Manfiy son")
else:
    print("Son 0 ga teng")
21.
son3=int(input("Sonni kiriting"))
if son3>10 and son3<100:
    print("Ikki xonali son")
22.
son3=int(input("Sonni kiriting"))
if son3<0 or son3>100:
    print("Son 0 dan kichik yoki 100 dan katta")
23.
son1=int(input("1-sonni kiriting"))
son2=int(input("2-sonni kiriting"))
son3=int(input("3-sonni kiriting"))
if son1>son2 and son1>son3:
    print(f"Eng katta son:{son1}")
elif son2>son1 and son2>son3:
    print(f"Eng katta son:{son2}")
else:
    print(f"Eng katta son:{son3}")
24.
login=input("Login kiriting")
parol=int(input("Parol kiriting"))
if login =="Sardor" and parol ==2012:
    print("Kirish muvaffaqiyatli")
25.
unliHarflar="aeiouAEIOU"
matn=input("Matn kiriting")
for harf in matn:
    if harf in unliHarflar:
        print(harf)
26.
son1=int(input("1-sonni kiriting"))
son2=int(input("2-sonni kiriting"))
son3=int(input("3-sonni kiriting"))
son4=int(input("4-sonni kiriting"))
son5=int(input("5-sonni kiriting"))
print(son1+son2+son3+son4+son5/5)
27.
print(m.pi*m.pi)
28.
x="Python dasturlash tili"
d=x.split()
print(d)
29.
Tuple = ("John", "Peter", "Vicky")
x = "#".join(Tuple)
print(x)
30.
c="Hello World"
x=c.upper()
print(x)
x2=c.lower()
print(x2)
31.
for i in range(1,51,1):
    if i%2==0:
        print(f"{i} juft son")
32.
for i in range(1,51,1):
    if i%2!=0:
        print(f"{i} toq son")
33.
list1=[7,2,9,4,5]
kichik=list1[2]
for i in list1:
    if i<kichik:
        kichik=i
print(f"Eng kichik son:{kichik}")
34.
son=int(input("son kiriting: "))
faktarial=1
for i in range(1,son+1):
    faktarial*=i
    print(f"son faktarialari: {son}{faktarial}")
35.
matn=int(input("son kiriting: "))
for i in range(1, matn+1):
    son=son*i   
print(f"{son}")
36.
x="Hello my brother"
y=x.count("o")
print(y)
37.
son4=int(input("Sonni kiriting: "))
if son4==3 or son4==2:
    print("Son4, 3ga va 1ga tub ")
else:
    print("Sonlar tub emas")
38.
x2="Abrakadabra"
y2=x2.count("a")
print(y2)
39.
def is_palindrome(word):
    return word == word[::-1]
words = ["level", "kok", "salom", "non"]

for word in words:
    if is_palindrome(word):
        print(f"{word} — palindrom.")
    else:
        print(f"{word} — palindrom emas.")
40.
for i in range(1,101,1):
    print(i)
    if i%3==0 or i%5==0:
        print(f"{i} 3 ga yoki 5ga bo'linadi")
41.
list5=[1,4, 12, -12].sort()
print(list5)
42.
43.
n=int(input("Sonni kiriting"))
print(n*(n+1)/2)
44.
print(m.gcd(2))
print(m.lcm(2))
45.
v="Hello I'm Sardor"
print(len(v))
46.
Juftlar=[1,2,3,4,5,6,7,8,9,10]
for i in Juftlar:
    if i%2==0:
        print(i)
47.
for i in range(1,101,1):
    if i%3==0:
        print("Fizz")
    elif i%5==0:
        print("Buzz")
    elif i%3==0 and i%5==0:
        print("FizzBuzz")
48.
k="hello, hello ma brother"
o=k.count("hello")
print(o)
49.
son="1234567890"
matn = 'hg126fgh'
for char in son:
    if char in matn:
        print(char)
if matn ==123:
    print("Ha")
else:
    print("Yo'q")
50.
foydalanuvchi=int(input("Son kiriting"))
foydalanuvchi2=int(input("Son kiriting"))
amal=input("Amal kiriting")
if amal=="+":
    print(foydalanuvchi+foydalanuvchi2) 
elif amal=="-":
    print(foydalanuvchi-foydalanuvchi2)
elif amal=="*":
    print(foydalanuvchi*foydalanuvchi2)
elif amal=="/":
    print(foydalanuvchi/foydalanuvchi2)
else:
    print("Bunday amal mavjud emas")
import math
age=22
height=5.1
complexNum= 3+8j

#area of triangle
base=float(input('Enter base of the triangle : ' ))
heightofTriangle=float(input('Enter height of the triangle : '))
areaofTriangle= 0.5*base*heightofTriangle
print('Area of triangle is : ',areaofTriangle)

#perimeter of triangle
sidea=float(input("Enter side a of triangle : "))
sideb=float(input("Enter side b of triangle : "))
sidec=float(input("Enter side c of triangle : "))
perimeterofTriangle= sidea + sideb + sidec
print(perimeterofTriangle)

#area and perimeter of rectangle
length=float(input("Enter length of a rectangle : "))
width=float(input("Enter height of rectangle : "))
areaofRectangle=length*width
print(areaofRectangle)
perimeterofRectangle=2 * (length+width)
print(perimeterofRectangle)

#area and circumference of circle
radius=float(input("Enter radius of a circle : "))
areaofCircle=3.14*(radius*radius)
circumference=2*3.14*radius
print(areaofCircle)
print(circumference)

#slope,x-intercept and y-intercept find
m=2
c=-2
y=(0,c)
x=(-c/m , 0)
print("X intercept is : " , x)
print("Y intercept is : ", y)
print("slope is : ",m)

#find slope and euclidean distance 
x1=2
x2=6
y1=2
y2=10
p1=(2,2)
p2=(6,10)
m=(y2-y1)/(x2-x1)
Euclidean_distance=math.dist(p1,p2)
print("Slope is : ",m)
print("Euclidean distance is : ",Euclidean_distance)

#Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
for x in range(-6,2):
    y=x**2 + (6*x )+9
    print(f"x={x} ,  y={y}")
    if y==0:
        print(f'found it y is 0 when x={x}')
       

#find length and compare
word1="python"
word2="dragon"
print(len(word1)!=len(word2))

#find on in above words
print("on" in word1 and "on" in word2)

#No on in above words
print(not("on" in word1 and "on" in word2))

#find the length of word1 convert it to float and then string
lengthofword1=len(word1)
print(lengthofword1)
length_float=float(lengthofword1)
print(length_float)
length_string=str(lengthofword1)
print(length_string)

#find word in sentence
sentence1="I hope this course is not full of jargon."
print("jargon" in sentence1)

#number is even or not check
num=int(input("give a number : "))
if num % 2 == 0 :
    print("Even")
else:
    print("Odd")

#floor division
num1=7
num2=3
print(num1//num2 == int(2.7))

# Check if type of '10' is equal to type of 10
print(type('10') == type(10))

# Check if int('9.8') is equal to 10
strToint=int(float('9.8'))
print(strToint==10)

#calculate pay of person
hours=int(input("Enter hours : "))
rate=int(input("Enter rate : "))
pay=hours*rate
print(pay)

#Calculate the number of seconds a person can live
years=int(input("Enter years :"))
print(years*365*24*60*60)

#print table using nested loops
for i in range(1,6):
    print(i,end=" ")
    for j in range(4):
        print(i**j,end=" ")
    print()
    


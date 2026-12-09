# Day 2 : 30 Days of python programming
first_name="Prachi"
last_name="Patel"
full_name="Prachi Patel"
country="India"
city="Gandhinagar"
age=22
year=2026
is_married='No'
is_true=True
is_light_on=False
time,date,day=11,'9th december',"wednesday"
#check data type of all variables
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(time))
print(type(date))
print(type(day))
#finding length of firstname
print(len(first_name))
#compare length of firstname and lastname
comparelen=len(first_name)==len(last_name)
print(comparelen)

#declaring nums
num_one=5
num_two=4
#addition
total=num_one+num_two
print(total)
#subtraction
diff=num_one-num_two
print(diff)
#multiply
product=num_two*num_one
print(product)
#divide
division=num_one/num_two
print(division)
#modulus
remainder=num_one%num_two
print(remainder)
#exponential
exp=num_one**num_two
print(exp)
#floor division
floor_division=num_one//num_two
print(floor_division)

#area of circle
radius=30
area_of_circle=3.14*(30*30)
print(area_of_circle)
#circumference of circle
circum_of_circle=2*3.14*radius
print(circum_of_circle)
#take radius from user
radius1=float(input("Enter radius"))
area1=3.14*radius1*radius1
print(area1)
#take inputs from user
firstName=input("Enter your firstName : ")
print(firstName)
lastName=input("Enter your lastName : ")
print(lastName)
Country=input("Enter your Country name : ")
print(Country)
Age=int(input("Enter your age : "))
print(Age)
#run the code, python all keywords will show 
help('keywords')
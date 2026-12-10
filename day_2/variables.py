#Day 2: 30 Days of python programming
#===================================================================================================

#Exercises: Level 1

#3
first_name = 'Иван'
#4
last_name = 'Петров'
#5
full_name = first_name,last_name
#6
country = 'Russia'
#7
city = 'Kirov'
#8
age = 15
#9
year = 2026
#10
is_married = True
#11
is_true = 1
#12
is_light_on = True
#13
a,b, = 10,True

#===================================================================================================

#Exercises: Level 2

#1 
print('Тип переменной first_name = ', type(first_name))
print('Тип переменной last_name = ', type(last_name))
print('Тип переменной full_name = ', type(full_name))
print('Тип переменной country = ', type(country))
print('Тип переменной city = ', type(city))
print('Тип переменной age = ', type(age))
print('Тип переменной year = ', type(year))
print('Тип переменной is_married = ', type(is_married))
print('Тип переменной is_true = ', type(is_true))
print('Тип переменной is_light_on = ', type(is_light_on))
print('Тип переменной a = ', type(a))
print('Тип переменной a = ', type(b))

#2
print(len(first_name)) 

#3
first_name_length = len(first_name)
last_name_length = len(last_name)
kjhskdfj = (first_name_length,last_name_length)
print(min(len(first_name),len(last_name)))

#4
num_one = 5
num_two = 4
#4.i
total = num_one + num_two
#4.ii
diff = num_two - num_one
#4.iii
product = num_two * num_one
#4.iv
division = num_one / num_two
#4.v
remainder = num_two % num_one
#4.vi
exp = num_one ** num_two
#4.vii
floor_division = num_one // num_two

#5
radius = 30
#5.i
area_of_circle = 3.14 * radius ** 2
#5.ii
circum_of_circle = 2 * 3.14 * radius
#5.iii
radius = float(input('Радиус круга:'))
area_of_circle = 3.14 * radius ** 2
print(str(area_of_circle))

#6
first_name = input('Введите имя: ')
last_name = input('Введите фамилию: ')
country = input('Введите страну проживания: ')
age = input('Введите Ваш возраст: ')
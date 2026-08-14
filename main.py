# Seatwork 1
from pyscript import display, document


fullname = 'Ramone Pierre Velasquez Betilez'  # string
age1 = 15  # integer
height1 = 167.64  # float
countries_visit = ['Switzerland', 'Spain', 'Greece']  # list
student_type = False
stuff = {'color' : 'red', 'car_brand' : 'Toyota', 'shoe_size': 9, 'best_friend' : 'Akio'}  # dict
fruits = ['Apple' , 'Grapes' 'Oranges', 'Strawberry', 'Banana']  # list
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")  # tuple

document.getElementById('result').innerHTML = f'Hello! My name is <i> {fullname} </i>. I am {age1} years old, and my height is <i> {height1} </i>. The countries that I wanted to visit are <i> {countries_visit} </i>. Am I a new student? <i> {student_type} </i>. My favorite stuffs are <i> {stuff} </i>, while my favorite fruits are <i> {fruits} </i>. Anyways, the days of the week are <i> {days} </i>.'

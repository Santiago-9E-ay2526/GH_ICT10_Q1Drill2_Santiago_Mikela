# Working with Numbers
from pyscript import display, document

#adds two numbers
def adding_numbers(e): 
     document.getElementById('result').innerHTML = " "      #clearing the previous output
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     sum = number1 + number2

     display(f'The sum of {number1} and {number2} is {sum}', target='result')


# subtracts two numbers
def subtracting_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     difference = number1 - number2

     display(f'The difference of {number1} and {number2} is {difference}', target='result')


# multiplies two numbers
def multiplying_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     product = number1 * number2

     display(f'The product of {number1} and {number2} is {product}', target='result')


# divides two numbers
def divide_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     quotient = number1 / number2

     display(f'The quotient of {number1} divided by {number2} is {quotient}', target='result')


# divides two numbers and rounds it off
def floor_dividing_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     floorQuotient = number1 // number2

     display(f'The quotient of {number1} divided by {number2}, rounded off, is {floorQuotient}', target='result')


# multiplies a number by its exponent
def exponentiating_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     exponentiation = number1 ** number2

     display(f'The product of {number1} to the power of {number2} is {exponentiation}', target='result')


# calculates the remainder
def remaindering_numbers(e):
     document.getElementById('result').innerHTML = " "
     number1 = float(document.getElementById('num1').value)
     number2 = float(document.getElementById('num2').value)
     remainder = number1 % number2

     display(f'The remainder of {number1} divided by {number2} is {remainder}', target='result')


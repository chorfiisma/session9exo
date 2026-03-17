#ex1

hours = float(input("Hours: "))
rate = float(input("Rate: "))

if hours > 40:
    extra = hours - 40
    pay = 40 * rate + extra * rate * 1.5
else:
    pay = hours * rate

print("Pay =", pay)

#ex2

hours = float(input("Hours: "))
rate = float(input("Rate: "))

if hours > 40:
    extra = hours - 40
    pay = 40 * rate + extra * rate * 1.5
else:
    pay = hours * rate

print("Pay =", pay)

#ex3

score = int(input("Score: "))

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

#ex4

credits = int(input("Credits: "))

if credits < 7:
    print("Freshman")
elif credits < 16:
    print("Sophomore")
elif credits < 26:
    print("Junior")
else:
    print("Senior")

#ex5

weight = float(input("Weight (pounds): "))
height = float(input("Height (inches): "))

bmi = (weight * 720) / (height ** 2)

if bmi < 19:
    print("Below")
elif bmi <= 25:
    print("Healthy")
else:
    print("Above")

#ex6

start = float(input("Start time (e.g. 18.5 for 18:30): "))
end = float(input("End time (e.g. 22.0): "))

if end <= 21:
    pay = (end - start) * 2.5

elif start >= 21:
    pay = (end - start) * 1.75

else:
    before = 21 - start
    after = end - 21
    pay = before * 2.5 + after * 1.75

print("Total pay =", pay)

#ex7

n = int(input("n: "))

a = 0
b = 1
count = 0

while count < n:
    print(a)
    a, b = b, a + b
    count = count + 1

#ex8

import math

n = int(input("Number: "))
i = 2

while i <= math.sqrt(n):
    if n % i == 0:
        print("Not prime")
        break
    i = i + 1
else:
    print("Prime")

#ex9

import math

n = int(input("Number: "))
i = 2

while i <= math.sqrt(n):
    if n % i == 0:
        print("Not prime")
        break
    i = i + 1
else:
    print("Prime")

#ex10

import math

n = int(input("n: "))

for num in range(2, n + 1):
    i = 2
    is_prime = True

    while i <= math.sqrt(num):
        if num % i == 0:
            is_prime = False
            break
        i = i + 1

    if is_prime:
        print(num)


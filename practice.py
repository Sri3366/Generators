#Even numbers generator using generators
def even_numbers(n):
    for i in range(2, n+1, 2):
        yield i

print(list(even_numbers(10)))

#generator without a loop in it
#returning a different values using a generator
def display():
    yield 20
    yield 37
    yield 44

gen1=display()
print(next(gen1))
print(next(gen1))
print(next(gen1))

#generator with a loop
def numbers(n):
    for i in range(n):
        yield i

for num in numbers(5):
    print(num)

#printing squares using generator
def squares_gen(n):
    for i in range(n):
        yield i*i
sq=squares_gen(5)
print(next(sq))
print(next(sq))
print(next(sq))

#printing fibonacci numbers using generators
def fibonacci(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

#for num in fibonacci(50):     these two statements print fibonacci numbers upto 50
#    print(num)
fib=fibonacci(5)  
print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))

#simulating sensor reading using a generator
import random
def sensor():
    reading=0
    while True:
        reading+=random.uniform(0,1)
        yield reading
s1=sensor()
print(next(s1))
print(next(s1))
print(next(s1))

#infinite number genrator until you stop manually by raising StopIteration
def infinite_numbers():
    num = 1
    while True:
        yield num
        num += 1

g = infinite_numbers()
print(next(g))
print(next(g))
print(next(g))

#Reading Large File
def read_file(file_name):
    with open(file_name, "r") as file:
        for line in file:
            yield line

for line in read_file("data.txt"):
    print(line)


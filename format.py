name = "Nurullah"
surname = "Özimamoğlu"
age = 12
print("My name is {} {}".format(name,surname))
print("My name is {1} {0}".format(name,surname))
print("My name is {s} {n}".format(n = name,s = surname))
print("My name is {s} {n} and I'm {a} years old.".format(n = name,s = surname,a = age))

result = 200/700
print(result)
print("the result is {r:1.3}".format(r = result))

print(f"My name is {surname} {name} and I'm {age} years old.")
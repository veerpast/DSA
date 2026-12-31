def evenOdd(x):
    if x % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
print(evenOdd(10))  # Output: Even    

def student(fname, lname):
    print(fname, lname)

student(fname='Geeks', lname='Practice')
student(lname='Practice', fname='Geeks')

#3. Positional Arguments: values are assigned to parameters based on their order in the function call.
def nameAge(name, age):
    print("Hi, I am", name)
    print("My age is ", age)

print("Case-1:")
nameAge("Olivia", 27)

print("Case-2:")
nameAge(27, "Olivia")





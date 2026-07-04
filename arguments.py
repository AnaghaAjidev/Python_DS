def myFun(x,y=50):         #default arguments - use a predefined value when no value is passed during the function call
    print("x:",x)
    print("y:",y)
myFun(10)

def student(fname, lname):      #keyword arguments - order does not matter
    print(fname, lname)
student(fname='Geeks', lname='Practice')
student(lname='Practice', fname='Geeks')

def nameAge(name, age):         #positional arguments - values are assigned to parameters based on their order
    print("Hi, I am", name)
    print("My age is ", age)
print("Case-1:")
nameAge("Olivia", 27)
print("Case-2:")
nameAge(27, "Olivia")

def myFun(*args, **kwargs):             #arbitrary arguments - allow functions to accept multiple values.
    print("Non-Keyword Arguments (*args):")        #*args stores extra positional arguments.
    for arg in args:                               #**kwargs stores extra keyword arguments.
        print(arg)
    print("Keyword Arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"{key} == {value}")
myFun('Hey', 'Welcome', first='Geeks', mid='for', last='Geeks')


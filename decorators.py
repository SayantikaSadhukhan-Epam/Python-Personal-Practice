def add(a,b):
    print(a + b)

def outer_func():
    def inner_func():
        print("from inner function") 
    return inner_func

div1 = outer_func()
div1()

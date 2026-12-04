"""
def outer_func():
    a = "Hey its outter function"
    def inner_func():
        b = "Hey its inner function"
        print(b)
        nonlocal a
        a = "Modified inner function"
        print(a)

    inner_func()
outer_func()
# inner_func()  # This will cause an error because inner_func is not defined in the global scope
"""

def outer_func(a):
    def inner_func():
        print(a)
    return inner_func
closure_func = outer_func("Hey its outter function")
print(closure_func())
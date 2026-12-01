a=12

def func():
    global a
    a=a+12
    print(a)
    a=100
    print(a)

print(a)
func()
print(a)
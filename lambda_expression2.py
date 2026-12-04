#lambda function can use conditional expressions (if-else) to return different results based on a condition
"""
check = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(check(10))
print(check(-5))
print(check(0))
"""

# List Comprehension: Lambda can be combined with list comprehensions to apply the same operation to multiple values in a compact way.
"""
function = [lambda args=x: args*10 for x in range(1, 6)]
for func in function:
    print(func())
"""



#Returning Multiple Results: Although a lambda can contain only one expression, it can still return multiple results by combining them into a tuple.
"""
calc = lambda x,y:(x+y , x*y)
result = calc(5, 10)
print("Sum:", result[0])
print("Product:", result[1])
print(result)
"""


#use of lambda expression in filter(),map() and reduce() functions

from functools import reduce
"""
c=[1,2,3,4,5,6,7,8]
even = list(filter(lambda x: x%2==0, c))
print(even)

double = list(map(lambda x: x*2, c))
print(double)
"""
a = [2, 4, 6, 8]
r = reduce(lambda result, current: result + current, a)
print(r)





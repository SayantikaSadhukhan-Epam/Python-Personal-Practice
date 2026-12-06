s1={1,2,3}
print(id(s1))
s1.add(4)
print(s1)
print(id(s1))
s2=s1
s2.add(6)
print(s1==s2)
print(s1 is s2)
print(type(s1))
s1.add(frozenset(s2))
print(s1)
print(1 in s1)
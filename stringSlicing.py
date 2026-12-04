s="12345"
print(s[1:4])  # Output: 234
print(s[:3])   # Output: 123
print(s[2:])   # Output: 345    
print(s[::-1]) # Output: 54321


sequence = "    Hello, World!"
print(sequence.strip())  # Output: "Hello, World!"


s="Hello, World! "
print(s *2) 

#STRING FORMATING
name = "Alice"
age = 30
print("My name is {} and I am {} years old.".format(name, age))  # Output: My name is Alice and I am 30 years old.
print(f"My name is {name} and I am {age} years old.")  # Output: My name is Alice and I am 30 years old.


print("Ali" in name)
print("Bob" in name)
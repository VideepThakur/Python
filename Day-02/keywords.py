import keyword

# Print all Python keywords
print(keyword.kwlist)

# Print total number of keywords
print(len(keyword.kwlist))


# Integer datatype - stores whole numbers
a = 10

# Float datatype - stores decimal numbers
b = 10.3
c = 100.83

print(type(a))
print(type(b))
print(type(c))


# String datatype - stores text
s = "Hello World"

# String datatype - stores a single character
ch = 't'

print(type(s))
print(type(ch))


# List datatype - stores multiple values and can be changed
l = [1, 2, 3, 4, 5]

# Tuple datatype - stores multiple values and cannot be changed
t = (1, 2, 3, 4, 5)

print(type(l))
print(type(t))


# Set datatype - stores unique values
st = {1, 2, 3, 4}

# Dictionary datatype - stores data in key-value pairs
dt = {1: 1, 2: 2, 3: 3}

print(type(st))
print(type(dt))


# Boolean datatype - stores True or False
status = True

# NoneType - represents no value
a = None

print(type(status))
print(type(a))
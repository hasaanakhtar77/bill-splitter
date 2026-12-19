import gc
import sys

# 1. Dynamic typing
x = 42
print(type(x), id(x))
x = "hi"
print(type(x), id(x))

# 2. b = a is not a copy, 3. == vs is
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(a is b)

c = [1, 2, 3, 4]
print(a == c)
print(a is c)

x = None
print(x is None)

p = 256
q = 256
print(p is q)

# 4. Immutable vs mutable
n = 10
n_id = id(n)
n += 1
print(n_id == id(n))

nums = [10]
nums_id = id(nums)
nums += [11]
print(nums_id == id(nums))

# 5. Reference counting
obj = []
print(sys.getrefcount(obj))

# 6. Garbage collector (reference cycle)
left = []
right = []
left.append(right)
right.append(left)
del left, right
print(gc.collect())
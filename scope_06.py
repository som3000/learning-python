def fn(a,b):
  '''This will sum the numbers'''
  c = a+b
  return c


# print(fn(1,2))
# print(fn.__doc__)

sq = lambda x:x*x
myList = [1,2,3,4]

# print(list(map(sq, myList )))

def fac(n):
  if(n==1):
    return 1
  return n * fac(n-1)

# print(f"factorial of 5 -> {fac(5)}")

def digitSum(n):
  if(n ==0):
    return 0
  
  return n%10 + digitSum(n//10)
  
print(f"digit sum of 12345 -> {digitSum(12345)}")
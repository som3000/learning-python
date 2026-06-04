def fib (n):
  if(n==1 or n==0):
    return n
  
  # print(fib(n-1))
  return fib(n-2)+fib(n-1)


for i in range(10):
  print(f"{i} Term in Fibonacci Series is -> {fib(i)}")
# fib(10)
  
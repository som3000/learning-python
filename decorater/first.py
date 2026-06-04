
def repeat(num):
  def decorater(func):
    def wrapper():
      for i in range(num):
        func(i)
    return wrapper
  return decorater

@repeat(5)
def display(times):
  print(f"{times} -> Hello World")

display()
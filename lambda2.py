def greet():
    print("Hello!")

say_hello = lambda : print("Hello!")
say_goodbye = lambda : print("Godbye!")

greet()
print(greet.__name__)
say_hello()
print(say_hello.__name__)
say_goodbye(print)
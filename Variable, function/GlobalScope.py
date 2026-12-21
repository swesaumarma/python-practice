name = input("What's Your name? ")  # Global variable (accessible everywhere)

def main():
    hello(name) # Pass the global variable to hello()

def hello(to):
    print(to)                       

main()

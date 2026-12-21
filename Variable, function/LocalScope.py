def main():
    name = input("what's name? ")  # 'name' is a local variable inside main()
    hello(name)                    # Pass local variable to hello()

def hello(to):
    print(to)                     

main()

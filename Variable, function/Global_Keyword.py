#Side Effect Global keyword

emotion = "haaha" #Global Variable

def main():
    global emotion #modify global keyword
    say("is anyone there? ")
    emotion = "Sad"
    say("oh! hi>")

def say(phrase): 
    print(phrase + " " + emotion)

main()    
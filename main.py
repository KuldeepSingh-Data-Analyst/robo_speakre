import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ == '__main__':
    print("Hi, I am Robo 22.0 created by Kuldeep.")
    while True:
        x = input("Enter what you want me to speak: ")
        if x.lower() == "exit":
            speak("Goodbye! 'friends' meet you soon")
            break
        speak(x)

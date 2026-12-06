import pyttsx3

engine = pyttsx3.init()
me = "My name is saman jeddi and i'm gonna be the best programmer in the world."

engine.say(me)
print(me)
engine.runAndWait()
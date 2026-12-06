import pyttsx3

engine = pyttsx3.init()
my_love = 'asal'

engine.say(f"I love you {my_love}")
print(f"I love you {my_love}")
engine.runAndWait()
import pyttsx3

engine = pyttsx3.init()

# Voice settings
engine.setProperty('rate', 170)   # speaking speed
engine.setProperty('volume', 1.0) # volume

voices = engine.getProperty('voices')

# Female voice (usually index 1 on Windows)
engine.setProperty('voice', voices[1].id)


def speak(text):

    print("Assistant:", text)

    engine.say(text)
    engine.runAndWait()
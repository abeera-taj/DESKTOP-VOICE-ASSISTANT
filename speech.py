import speech_recognition as sr

recognizer = sr.Recognizer()
# recognizer.energy_threshold = 300
# recognizer.pause_threshold = 0.8

# WAKE_WORDS = ["monkey", "hi"]
WAKE_WORDS = ["hello", "hey", "hi", "monkey"]

def listen_for_wake_word():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)

        while True:
            print("🟡 Waiting for wake word...")
            recognizer.energy_threshold = 1000
            recognizer.pause_threshold = 0.8
            audio = recognizer.listen(source)

            try:
                text = recognizer.recognize_google(audio).lower()
                print(f"Heard: '{text}'")

                for word in WAKE_WORDS:
                    if word in text:
                        print("✅ Wake word detected!")
                        return True

            except Exception as e:
                print("Wake word error:", e)


def listen_command():
    with sr.Microphone() as source:
        print("🎤 Listening for command...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("Command:", command)
        return command.lower()

    except Exception as e:
        # print(f"Heard: '{text}'")
        print("Command error:", e)
        return None
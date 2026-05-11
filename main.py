# from speech import listen_for_wake_word, listen_command
# from commands import interpret_command
# from executor import execute

# print("🤖 Assistant is running...")

# while True:

#     # Step 1: Wait for wake word
#     if listen_for_wake_word():

#         # Step 2: Listen for actual command
#         command = listen_command()

#         if command:
#             intent = interpret_command(command)
#             response = execute(intent["action"])

#             print("Assistant:", response)


from speech import listen_for_wake_word, listen_command
from commands import interpret_command
from executor import execute
from speaker import speak
import time


ACTIVE_TIMEOUT = 60  # seconds

print("🤖 Assistant running...")

while True:

    # Wait for wake word
    if listen_for_wake_word():
        print("👀 I'm awake...")

        last_active_time = time.time()

        while True:
            command = listen_command()

            if command:
                intent = interpret_command(command)
                response = execute(intent)

                # print("Assistant:", response)
                speak(response)

                # reset timer after every command
                last_active_time = time.time()

            # check inactivity
            if time.time() - last_active_time > ACTIVE_TIMEOUT:
                print("😴 Going back to sleep...")
                break
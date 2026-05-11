
# from calendar_service import create_event
# import webbrowser
# import subprocess
# import json
# import pyautogui
# import time
# import subprocess

# EVENT_FILE = "events.json"

# def save_event(event):
#     try:
#         with open(EVENT_FILE, "r") as f:
#             data = json.load(f)
#     except:
#         data = []

#     data.append(event)

#     with open(EVENT_FILE, "w") as f:
#         json.dump(data, f, indent=4)


# def execute(intent):

#     action = intent.get("action")

#     if action == "open_chrome":
#         subprocess.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
#         return "Opening Chrome"

#     elif action == "open_whatsapp":
#         webbrowser.open("https://web.whatsapp.com")
#         return "Opening WhatsApp"

#     elif action == "open_youtube":
#         webbrowser.open("https://youtube.com")
#         return "Opening YouTube"

#     elif action == "create_event":

#         title = intent.get("text")
#         date = intent.get("date")
#         response = create_event(title, date)
#         return response

#     elif action == "create_event":

#         event = {
#             "title": intent.get("text"),
#             "date": intent.get("date")
#         }

#         save_event(event)

#         return f"Event saved for {intent.get('date')}"
#     elif action == "create_todo":

#         full_text = intent.get("text")

#     # Extract tasks after colon
#         if ":" in full_text:
#             tasks = full_text.split(":")[1]
#         else:
#             tasks = full_text

#         task_list = tasks.split(",")

#          # Open Notepad
#         subprocess.Popen("notepad.exe")
#         time.sleep(2)
#     # Title
#         pyautogui.write("TODO LIST\n", interval=0.05)
#         pyautogui.write("====================\n\n", interval=0.05)

#     # Write tasks
#         for task in task_list:
#             pyautogui.write(f"• {task.strip()}\n", interval=0.05)

#     return "Your todo list has been created"

#     else:
#         return "Sorry, I didn't understand"

from calendar_service import create_event
import webbrowser
import subprocess
import json
import pyautogui
import time

EVENT_FILE = "events.json"


def save_event(event):
    try:
        with open(EVENT_FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(event)

    with open(EVENT_FILE, "w") as f:
        json.dump(data, f, indent=4)


def execute(intent):

    action = intent.get("action")

    # OPEN CHROME
    if action == "open_chrome":
        subprocess.Popen(
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        )
        return "Opening Chrome"

    # OPEN WHATSAPP
    elif action == "open_whatsapp":
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp"

    # OPEN YOUTUBE
    elif action == "open_youtube":
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    # CREATE GOOGLE CALENDAR EVENT
    elif action == "create_event":

        title = intent.get("text")
        date = intent.get("date")

        response = create_event(title, date)

        # Save locally also
        event = {
            "title": title,
            "date": date
        }

        save_event(event)

        return response

    # CREATE TODO LIST
    # elif action == "create_todo":

    #     full_text = intent.get("text")

    #     # Extract tasks after colon
    #     if ":" in full_text:
    #         tasks = full_text.split(":")[1]
    #     else:
    #         tasks = full_text

    #     task_list = tasks.split(",")

    #     # Open Notepad
    #     subprocess.Popen("notepad.exe")

    #     time.sleep(2)

    #     # Write heading
    #     pyautogui.write("TODO LIST\n", interval=0.05)
    #     pyautogui.write("====================\n\n", interval=0.05)

    #     # Write tasks
    #     for task in task_list:
    #         pyautogui.write(
    #             f"• {task.strip()}\n",
    #             interval=0.05
    #         )

    #     return "Your todo list has been created"
    elif action == "create_todo":

        full_text = intent.get("text").lower()

    # Remove trigger phrases
        trigger_phrases = [
            "make a todo list",
            "make me a todo list",
            "create a todo list",
            "create todo list",
            "make a list"
        ]

        for phrase in trigger_phrases:
            full_text = full_text.replace(phrase, "")

    # Remove colon if present
        full_text = full_text.replace(":", "").strip()

    # Split tasks
        task_list = full_text.split(",")

    # Open Notepad
        subprocess.Popen("notepad.exe")

        time.sleep(2)

        # Write heading
        pyautogui.write("TODO LIST\n", interval=0.05)
        pyautogui.write("====================\n\n", interval=0.05)

    # Write tasks
        for task in task_list:

            cleaned_task = task.strip()
            if cleaned_task:
                pyautogui.write(
                    f"• {cleaned_task}\n",
                    interval=0.05
            )

        return "Your todo list has been created"

    # UNKNOWN COMMAND
    else:
        return "Sorry, I didn't understand"
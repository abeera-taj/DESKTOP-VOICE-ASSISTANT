import dateparser
import re

def interpret_command(text):

    text = text.lower()

    # OPEN CHROME
    if "chrome" in text:
        return {"action": "open_chrome"}

    # OPEN YOUTUBE
    if "youtube" in text:
        return {"action": "open_youtube"}

    # OPEN WHATSAPP
    if "whatsapp" in text:
        return {"action": "open_whatsapp"}

    # CALENDAR COMMANDS
    if any(word in text for word in ["schedule", "meeting", "event", "calendar"]):

        # extract probable date phrase
        date_match = re.search(
            r"(tomorrow.*|today.*|\d{1,2}.*(?:am|pm)|next .*|on .*|at .*)",
            text
        )

        date_text = date_match.group(0) if date_match else text

        parsed_date = dateparser.parse(
            date_text,
            settings={'PREFER_DATES_FROM': 'future'}
        )

        print("Extracted Date Text:", date_text)
        print("Parsed Date:", parsed_date)

        if parsed_date:
            return {
                "action": "create_event",
                "text": text,
                "date": parsed_date.strftime("%Y-%m-%d %H:%M:%S")
            }
        # TODO LIST COMMAND
        # TODO LIST COMMAND
    if (
        "todo" in text
        or "to do" in text
        or "task list" in text
        or "make a list" in text
        ):

         return {
         "action": "create_todo",
         "text": text
    }       

    return {"action": "unknown"}
import difflib
import threading


def compare_versions(old, new):

    old_lines = old.splitlines()
    new_lines = new.splitlines()

    diff = difflib.ndiff(old_lines, new_lines)

    result = []

    for line in diff:

        if line.startswith("+"):
            result.append(("added", line[2:]))

        elif line.startswith("-"):
            result.append(("removed", line[2:]))

        elif line.startswith(" "):
            result.append(("same", line[2:]))

    return result


def is_significant_change(old, new):

    similarity = difflib.SequenceMatcher(None, old, new).ratio()

    # if similarity is less than 95%, consider it significant
    return similarity < 0.95


def send_notification(message):
    print("NOTIFICATION:", message)


def notify_async(message):

    thread = threading.Thread(
        target=send_notification,
        args=(message,)
    )

    thread.start()
import re


def funcFromText(text, digits):
    if re.fullmatch(r"^\d$", text):
        return digits + text if digits != "0" else text

    match_mult = re.fullmatch(r"^\*(\d)$", text)
    if match_mult:
        return str(int(digits) * int(match_mult[1]))

    match_div = re.fullmatch(r"^\/(\d)$", text)
    if match_div:
        return str(int(digits) // int(match_div[1]))

    match_replace = re.fullmatch(r"^(\d)->(\d)$", text)
    if match_replace:
        return digits.replace(match_replace[1], match_replace[2])

    match_oct = text == "oct"
    if match_oct:
        return oct(int(digits))[2:]

    match_bksp = text == "bksp"
    if match_bksp:
        return digits[:-1] if len(digits) > 1 else "0"

    raise Exception("Unknown button text")


with open("input.txt") as f:
    buttons = re.findall(r"\[(.+?)\]", f.read())

seen_digits = set(["0"])
func_queue = [("0", button) for button in buttons]
while func_queue:
    digits, button = func_queue.pop(0)
    next_digits = funcFromText(button, digits)

    if len(next_digits) > 4:
        continue
    if next_digits in seen_digits:
        continue

    seen_digits.add(next_digits)
    func_queue.extend([(next_digits, button) for button in buttons])

print(sum(map(int, seen_digits)))

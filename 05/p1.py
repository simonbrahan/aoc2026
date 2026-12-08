from itertools import product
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

reachable_nums = set()
for i in range(4):
    for combo in product(buttons, repeat=i):
        digits = "0"
        for func in combo:
            digits = funcFromText(func, digits)

        reachable_nums.add(int(digits))

print(sum(reachable_nums))

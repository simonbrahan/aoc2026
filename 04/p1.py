from math import ceil
from itertools import product


def instructionsOfLength(code, length):
    base_instruction = code[:length]
    wildcard_count = base_instruction.count("?")
    if wildcard_count == 0:
        return [base_instruction]

    wildcard_palette = set(char for char in code if char != "?")
    # Hack for code made entirely of wildcards:
    if not wildcard_palette:
        return ["y"]

    out = []
    for wildcards in product(wildcard_palette, repeat=wildcard_count):
        candidate = base_instruction
        for wildcard in wildcards:
            candidate = candidate.replace("?", wildcard, count=1)
        out.append(candidate)

    return out


def candidateMatchesCode(instruction, code):
    instruction_length = len(instruction)

    for idx, char in enumerate(code):
        if char == "?":
            continue

        if char != instruction[idx % instruction_length]:
            return False

    return True


def countInstructionsForCode(code):
    code_length = len(code)
    for i in range(1, code_length + 1):
        candidate_instructions = instructionsOfLength(code, i)
        for candidate_instruction in candidate_instructions:
            if candidateMatchesCode(candidate_instruction, code):
                return i


total_instructions = 0
with open("input.txt") as f:
    for line in f:
        min_instructions = countInstructionsForCode(line.strip())
        total_instructions += min_instructions

print(total_instructions)

def validLength(code, chunk_length):
    """
    Look at columns!
    Divide the input into chunks of length x
    Line the chunks up and look at each column
    If each column contains only a single colour (and maybe wildcards)
    then a valid instruction of length x can be created
    """
    columns = [set() for _ in range(chunk_length)]
    for idx, char in enumerate(input):
        if char == "?":
            continue

        columns[idx % chunk_length].add(char)

        if len(columns[idx % chunk_length]) > 1:
            return False

    return True


with open("input.txt") as f:
    input = "".join(f.read().splitlines())


for i in range(1, len(input) + 1):
    if validLength(input, i):
        print(i)
        break

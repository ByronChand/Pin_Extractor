📌 PIN Extractor

A small Python script that generates secret numeric codes (“PINs”) from poems or multiline strings.
Each PIN is created by examining every line of a poem and extracting the length of a specific word on that line.

✨ How It Works

For each poem:

The poem is split into lines.

Each line is split into words.

For a given line N, the program tries to take the N-th word (starting at 0).

If that word exists → its length is added to the PIN.

If the line does not have that many words → a 0 is added.

The result becomes a numeric string representing the poem.

🧠 Example Logic

Given this line:

shine in the sky


words = ["shine", "in", "the", "sky"]

On line 1 (index = 1), choose "in" → length 2

If the line were:

white and


words = ["white", "and"]

On line 2 (index = 2), there is no word[2] → add 0

📄 Code
def pin_extractor(poems):
    secret_codes = []
    for poem in poems:
        secret_code = ''
        lines = poem.split('\n')
        for line_index, line in enumerate(lines):
            words = line.split()
            if len(words) > line_index:
                secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'
        secret_codes.append(secret_code)
    return secret_codes

📝 Example Usage
poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

poem2 = 'The grass is green\nhere and there\nhoping for rain\nbefore it turns yellow'
poem3 = 'There\nonce\nwas\na\ndragon'

print(pin_extractor([poem, poem2, poem3]))

Output:
['5202', '3346', '50000']

🚀 Features

Handles any poem or multiline string

Automatically extracts PIN codes based on line/word patterns

Works with any number of poems

Simple and lightweight
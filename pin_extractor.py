def pin_extractor(poems):
    secret_codes = []  # This will store the PIN code for each poem
    
    # Loop through each poem provided in the list
    for poem in poems:
        secret_code = ''  # Start with an empty code for this poem
        
        # Split the poem into lines
        lines = poem.split('\n')
        
        # Loop through each line AND keep track of the line number (line_index)
        for line_index, line in enumerate(lines):
            
            # Split the line into individual words
            words = line.split()
            
            # Check if this line has a word at position line_index
            if len(words) > line_index:
                # Take the word at that index and append its length to the code
                secret_code += str(len(words[line_index]))
            else:
                # If the word doesn't exist, append '0'
                secret_code += '0'
                # 

        # Add the completed PIN code for this poem to the list
        secret_codes.append(secret_code)
    
    return secret_codes  # Return all generated codes

poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

poem2 = 'The grass is green\nhere and there\nhoping for rain\nbefore it turns yellow'
poem3 = 'There\nonce\nwas\na\ndragon'

print(pin_extractor([poem, poem2, poem3]))
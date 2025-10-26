females = ['Ana', 'Keisha', 'Lizzo', 'Rose', 'Yuki', 'Felicia', 'Maria', 'Brianna', 'Eva']

def character_count(names):
    # Join all names and convert to lowercase
    joining_low = "".join(names).lower()
    
    # Initialize an empty dictionary to hold letter counts
    letter_count = {}
    
    # Loop through each character directly (no index needed)
    for letter in joining_low:
        if letter in letter_count:
            letter_count[letter] += 1 # Increment count if letter already exists
            # an example of what will happen:
            # If letter is 'a' and letter_count = {'a': 2, 'b': 1}
            # Then letter_count['a'] += 1 will update it to {'a': 3, 'b': 1}
        
        else:
            # this is the first time we see this letter
            letter_count[letter] = 1 # this line will create the key and set its value to 1
    
    return letter_count
    # No need to manually track index
print(character_count(females))
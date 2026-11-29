# TODO 1. Read nato_phonetic_alphabet.csv into a DataFrame.
# TODO 2. Create a dictionary in this format: {"A": "Alfa", "B": "Bravo"}
#         Use a dictionary comprehension that loops with .iterrows().
# TODO 3. Ask the user to type a word.
# TODO 4. Create a list of the phonetic code words for each letter in their word.
# TODO 5. Print the list.
# TODO 6: Wrap the word input and list comprehension in generate_phonetic(), then call it.
# TODO 7: Catch the KeyError when the word has non-letters, print "Sorry, only letters in the alphabet please." and ask again.
# TODO 8: Only print the code word list if no error happened.

import pandas

def generate_phonetic():
    word = input("Type a word: ").upper()
    try:
        phonetic_code = [nato[letter] for letter in word]
    except KeyError:
        print("Sorry, only letters in the alphabet please.")
        generate_phonetic()
    else:
        print(phonetic_code)

data = pandas.read_csv("nato_phonetic_alphabet.csv")
nato = {row.letter: row.code for (index, row) in data.iterrows()}
generate_phonetic()
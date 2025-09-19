import pandas as pd

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}
data = pd.read_csv("nato_phonetic_alphabet.csv")
data_dict = {row.letter: row.code for (index, row) in data.iterrows()}
# shorter syntax: data_dict = data.set_index("letter")["code"].to_dict()
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
input_name = input("Please enter your name: ")
name_letters = list(input_name.upper())
phonetic_name = [data_dict[letter] for letter in name_letters]
# better approach
# phonetic_name = [data_dict[letter] for letter in input_name]
# Because list comprehension itself already produces a list. damn.
print(f"Your code name list is: {phonetic_name}")

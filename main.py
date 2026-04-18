# Syntax Tree WITHOUT benepar / torch / DLL errors
# Longer text version

import nltk
from nltk import CFG
from nltk.parse import ChartParser

# Sample text
sentence = "I love learning Natural Language Processing because it is very interesting"

# Define grammar
grammar = CFG.fromstring("""
S -> NP VP CONJ S2

NP -> Pronoun
VP -> Verb VP2
VP2 -> Gerund NP2
NP2 -> Adj Adj Noun

S2 -> Pronoun2 Verb2 Adv Adj2

Pronoun -> 'I'
Verb -> 'love'
Gerund -> 'learning'
Adj -> 'Natural' | 'Language'
Noun -> 'Processing'

CONJ -> 'because'

Pronoun2 -> 'it'
Verb2 -> 'is'
Adv -> 'very'
Adj2 -> 'interesting'
""")

# Create parser
parser = ChartParser(grammar)

# Tokenize
words = sentence.split()

# Parse sentence
for tree in parser.parse(words):

    # Show tree in terminal
    tree.pretty_print()

    # Open branch tree window
    tree.draw()
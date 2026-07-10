import spacy 

bob = spacy.load("en_core_web_sm")

text = "Bob was going to the store when he saw Margaret"

doc=bob(text)
for token in doc:
    print(f"{token.text:15} {token.pos_:10} {token.tag_:10}")
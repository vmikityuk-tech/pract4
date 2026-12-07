with open('input.txt', 'r', encoding='utf-8') as infile:
    text = infile.read()
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(text.upper())

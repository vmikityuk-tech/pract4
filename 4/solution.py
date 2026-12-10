with open('input.txt','r', encoding='utf-8') as inp:
    text = [line for line in inp if len(line.rstrip())>20]
with open('output.txt','w', encoding='utf-8') as outp:
    outp.writelines(text)
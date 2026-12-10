with open('input.txt','r',encoding='utf-8') as inp:
    text = ''.join(line[0] for line in inp)
with open('output.txt', 'w', encoding='utf-8') as outp:
    outp.write(text)
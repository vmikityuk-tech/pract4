with open('input.txt','r', encoding='utf-8') as inp:
    strc = [line for line in inp if line.strip()!='100']
with open('output.txt','w', encoding='utf-8') as outp:
    outp.writelines(strc)
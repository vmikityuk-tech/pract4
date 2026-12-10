import os

os.makedirs("simple", exist_ok=True)
output_path = os.path.join("simple", "output.txt")

with open('input.txt','r',encoding='utf-8') as inp:
    lines = inp.readlines()
with open('simple/output.txt', 'w', encoding='utf-8') as outp:
    outp.writelines(lines[1::2])
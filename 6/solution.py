with open('input.txt','r',encoding='utf-8') as inp:
    lines = inp.readlines()
with open('output.txt','w',encoding='utf-8') as outp:
    if not lines:
        outp.write('ERROR')
    else:
        try:
            n = int(lines[0].strip())
            if len(lines)-1==n:
                outp.write('YES')
            else:
                outp.write('NO')
        except ValueError:
            outp.write('ERROR')

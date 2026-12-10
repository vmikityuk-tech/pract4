with open('input.txt','r', encoding='utf-8') as inp:
    steps = [int(line.strip()) for line in inp]

if len(steps)==366:
    dmonth = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
else:
    dmonth = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

sr = []
crd = 0

for days in dmonth:
    msteps = steps[crd:crd+days]
    sredn = sum(msteps)/days
    sr+=[sredn]
    crd+=days

with open('output.txt','w', encoding='utf-8') as outp:
    for res in sr:
        outp.write(f'{round(res)}\n')


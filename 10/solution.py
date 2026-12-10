dmonth = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def todays(date_str):
    day, month = map(int, date_str.split('.'))
    return sum(dmonth[:month - 1]) + day

with open('input.txt', 'r', encoding='utf-8') as inp:
    lines = [line.strip() for line in inp if line.strip()]

cdays = todays(lines[0])
n = int(lines[1])

res = []
for i in range(2, 2 + n):
    cell_num, date_str = lines[i].split()
    storage_days = cdays - todays(date_str)
    if storage_days > 3:
        res.append(cell_num)

with open('output.txt', 'w', encoding='utf-8') as outp:
    outp.write('\n'.join(res))
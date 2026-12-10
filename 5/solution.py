try:
    with open('input.txt', 'r', encoding='utf-8') as inp:
        a = int(inp.readline())
        b = int(inp.readline())
        c = int(inp.readline())
    res = str(a/b+c)

except ValueError:
    res = 'data error'
except ZeroDivisionError:
    res = 'division by 0'

with open('output.txt','w', encoding='utf-8') as outp:
    outp.write(res)
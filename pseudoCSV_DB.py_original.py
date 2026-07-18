import csv
import numpy as np



# while True:
#     delim = input("(chr[1]) delim > ")
#     if len(delim) > 1:
#         print("1 char only.")
#     else:
#         break

phine = input("file: ")
with open(phile, newline='', encoding='utf-8') as data:
    datas = list(csv.reader(data))

print(f"len: {len(datas)}")
print(', '.join(datas[0]))
datas = datas[1:]
# datas = np.array([[p.split(delim)] for p in f])

idx, where, sort = None, None, None

while True:
    try:
        idx : int = int(input(f"(int) idx [0-{len(datas[0]) - 1}] > ").strip()) if idx is None else idx
        where : str = input("(str) where > ") if where is None else where


        if where != "*":
            datas = [k for k in datas if where.lower() in k[idx].lower()]
        
        if len(datas) < 1:
            print("you filtered everything out. exiting.")
            break

        sort : int = int((input("(0 | 1) sort > "))) if sort is None else sort

        if sort in (0, 1):
            if sort:
                si = int(input(f"(int) idx [0-{len(datas[0]) - 1}] > "))
                rev = input("(t|f) reverse > ").lower() == "t"
                datas = sorted(datas, key=lambda row: float( ''.join(c for c in row[si] if c.isdigit() or c == '.')), reverse=rev)

        widths = [
            max(len(str(row[i])) for row in datas)
            for i in range(len(datas[0]))
        ]

        for r in datas:
            print(" | ".join(
                str(cell).ljust(widths[i])
                for i, cell in enumerate(r)
            ))


        cont = input("(t|f) continue (w/ same selection)? > ")
        if cont != "t":
            break
        
        idx, where, sort = None, None, None

    except ValueError:
        print("please use integers")


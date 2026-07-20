# THANK YOU TO THOSE THAT MADE THESE MODULES. MUCH LOVE.
import csv
import copy
import math

### VARS
help = {
        "idx" : "(int) set index. before `where`. 0-index.",
        "where" : "(str) any matches, * for all. must be after `idx`.",
        "sort" : "(int) sorts based on index. only integers will be sorted. use `date` keyword to sort by date",
        "rev" : "(func) reverses list.",
        "print": "(func) prints filtered results",
        "len" : "(func) length of results",
        "head" : "(func) prints header",
        "quit" : "(func) quits script",
        "cls" : "(func) clear all queries, clear screen",
        "cmp" : "(int) compare, only for intge  rs. will remove any non-digit. supported: '>', '<', and '=' [cmp {idx} {sgn} {val}]",
        "mean": "(funcition) mean (average) of an index. only on numbers",
        "sum" : "(function) sums up all numbers of an index.",
        "last": "bring back the last dataset (depth 1)",
        "res": "reset data to original state.",
        "date": "set an index to be the date. d: day, m: month, y: year. usable in sort, restructured to y/m/d. [date {idx} d/m/y]",
        "help" : "..."
        }

###- HELPER FUNCS
def getsdata(phile : str) -> list:
    try:
        with open(phile, newline='', encoding='utf-8') as data:
            return list(csv.reader(data))
    except Exception as e:
        print(e)
#########################################################################
def gethelp(func : str = None) -> None:
    if func is None:
        print("\n".join(help.keys()))
        return
    if func in help:
        print(f"{func} :~ {help[func]}")
        return
    print(f"{func} is not a real command")

#########################################################################
def bak() -> None:
    global last
    last = copy.deepcopy(datas)
#########################################################################
def numerical(idx: int) -> list:
    nums = []
    for row in datas:
        val = ''.join(c for c in row[idx] if c.isdigit() or c == '.').strip()
        if val:
            nums.append(float(val))
    
    return nums
#########################################################################
def parsedate(s: str, fmt: str) -> tuple:
    try:
        parts = s.split('/')
        form = fmt.lower().split('/')
        y = int(parts[form.index('y')])
        m = int(parts[form.index('m')])
        d = int(parts[form.index('d')])

        return (y, m, d)
    except Exception as e:
        print(f"exep: {e}")
        return ()

    

#########################################################################
date_cache = []
def main() -> None:
    global datas, idx, where, last
    last = copy.deepcopy(datas)
    lastCMD = None
    next = 0
    while True:
        try:
            print(f"\nlen: {len(datas)}")
            usr = input("> ").split()
            if len(usr) == 0:
                if lastCMD:
                    usr = lastCMD
                else:
                    print("argument cannot be zero in length (no last command)")
            
            argc = len(usr)
            ix = len(head)
            i = 0
            while i < len(usr):
                if usr[i] == "help":
                    if i + 1< argc:
                        gethelp(usr[i+1])
                        i +=1 
                    else:
                        gethelp()
                        # i += 1
                    continue
                elif usr[i] == "idx":
                    if i + 1 < argc:
                        try:
                            idx = int(usr[i+1])
                            if idx >= ix:
                                print("out of index")
                        except ValueError:
                            print("please use ints.")
                        # i += 1
                    else:
                        print("no value provided")
                elif usr[i] == "where":
                    if i + 1 < argc:
                        bak()
                        if idx is None:
                            print("set idx first.")
                        which = usr[i+1]
                        if usr[i+1].startswith('\"'):
                            which = usr[i+1][1:]
                            i+=2                    
                            while i < argc:
                                if usr[i].endswith('\"'):
                                    which += " " + usr[i][:-1]
                                    break
                                else:
                                    which += " " + usr[i]

                                i += 1

                        if which != "*":
                            datas = [k for k in datas if which.lower() in k[idx].lower()]
                            # i += 1
                    else:
                        print("no value provided.")
                elif usr[i] == "sort":
                    if i + 1 < argc:
                        try:
                            bak()
                            si = int(usr[i+1])
                            if si < ix:
                                datas = sorted(datas, key=lambda row: float( ''.join(c for c in row[si] if c.isdigit() or c == '.')))

                            else:
                                print("index out of range")
                        except ValueError:
                            if usr[i+1] == "date":
                                bak()
                                datas = sorted(enumerate(datas), key=lambda x: date_cache[x[0]])
                                datas = [data[1] for data in datas] 
                                i += 1
                                
                            else:
                                print("please provide int")
                    else:
                        print("no index to sort on")
                elif usr[i] == "cmp":
                    if i + 3 < argc:
                        try:
                            bak()
                            ci = int(usr[i+1])
                            print(ci)
                            sgn = usr[i+2]
                            val = float(usr[i+3])
                            if ci >= ix:
                                print("index out of range")
                                continue
                            #print(float(''.join(c for c in datas[0][ci] if c.isdigit() or c == '.')))
                            try:
                                if sgn == ">":
                                    datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) > val]
                                elif sgn == "<":
                                    datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) < val]
                                elif sgn == "=":
                                    datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) == val]
                                else:
                                    print("provide a valid comparison.")
                            except ValueError:
                                print("comparison failed (no numerical values)")
                        except ValueError:
                            print("please use an integer.")
                elif usr[i] == "rev":
                    bak()
                    datas.reverse()
                elif usr[i] == "print":
                    if i + 2 < argc:
                        if usr[i + 1] == "row":
                            try:
                                pix = int(usr[i+2])
                                print(' | '.join(datas[pix]))
                                i += 2
                                next = pix + 1
                            except ValueError:
                                print("use a valid integer")
                        else: 
                            widths = [ max(len(str(row[i])) for row in datas) for i in range(len(datas[0])) ]
                            for r in datas:
                                print(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(r)))

                    elif i + 1 < argc:
                        if usr[i+1] == "next":
                            print(' | '.join(datas[next]))
                            next += 1
                            i +=1
                        else: 
                            widths = [ max(len(str(row[i])) for row in datas) for i in range(len(datas[0])) ]
                            for r in datas:
                                print(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(r)))

                    else: 
                        widths = [ max(len(str(row[i])) for row in datas) for i in range(len(datas[0])) ]
                        for r in datas:
                            print(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(r)))

                elif usr[i] == "len":
                    print(f"len: {len(datas)}")
                elif usr[i] == "head":
                    print(', '.join(f'[{i}] {j.strip()}' for i, j in enumerate(head)))
                elif usr[i] == "quit":
                    print("goodbye :p")
                    return
                elif usr[i] in ("cls", "clear"):
                    print("\033[H\033[2J", end="")
                    idx, where = None, None
                elif usr[i] == "mean":
                    if i + 1 < argc:
                        try:
                            mi = int(usr[i+1])
                            # print(mi)
                            m = numerical(mi)
                            print(sum(m)/len(m) if len(m) != 0 else "No numerical data")
                        except:
                            print("please use an integer")
                            continue 
                elif usr[i] == "sum":
                    if i + 1 < argc:
                        try:
                            si = int(usr[i+1])
                        except:
                            print("please use an integer")
                            continue
                        s = numerical(si)
                        print(sum(s) if len(s) != 0 else "No numerical data")
                elif usr[i] == "last":
                    datas = copy.deepcopy(last)
                elif usr[i] == "res":
                    datas = copy.deepcopy(origin)
                elif usr[i] == "date":
                    if i + 2 < argc:
                        try:
                            d_idx = int(usr[i+1])
                            fmt = usr[i+2]
                            date_cache = [parsedate(s[d_idx], fmt) for s in datas]
                            i += 2
                        except ValueError:
                            print("please use integers for index")
                    else:
                        print("not enough arguments")
                elif usr[i] == "pd":
                    print(date_cache)
                lastCMD = usr
                i += 1
        except Exception as e:
            print(f"\n\nERR: \n{e}\n")
###-------------------------------------------------------------------###

if __name__ == "__main__":
    ## INIT ONCE
    
    filename = input("CSV (comma delim)>> ")

    datas = getsdata(filename)
    head = datas[0]
    # print(", ".join(h.strip() for h in head))
    print(', '.join(f'[{i}] {j.strip()}' for i, j in enumerate(head)))

    datas = datas[1:]
    origin = copy.deepcopy(datas)
    idx, where, sort = None, None, None

    main()

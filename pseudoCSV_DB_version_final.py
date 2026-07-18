# THANK YOU TO THOSE THAT MADE THESE MODULES. MUCH LOVE.
import csv
import copy
import math

### VARS
help = {
        "idx" : "(int) set index. preceedes `where`",
        "where" : "(str) any matches, * for all. must proceed `idx`.",
        "sort" : "(int) sorts based on index. only integers will be sorted.",
        "rev" : "(func) reverses list.",
        "print": "(func) prints filtered results",
        "len" : "(func) length of results",
        "head" : "(func) prints header",
        "quit" : "(func) quits script",
        "cls" : "(func) clear all queries, revert back to original",
        "cmp" : "(int) compare, only for intgers. will remove any non-digit. supported: '>', '<', and '=' [cmp {idx} {sgn} {val}]",
        "median": "(funcition) median of an index. only on numbers",
        "last": "bring back the last dataset (depth 1)",
        "res": "reset data to original state.",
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

def main() -> None:
    global datas, idx, where, last
    og = copy.deepcopy(datas)
    last = copy.deepcopy(datas)
    while True:
        try:
            print(f"\nlen: {len(datas)}")
            usr = input("> ").split()
            if len(usr) == 0:
                print("argument cannot be zero in length")
            
            argc = len(usr)
            ix = len(head)
            i = 0
            while i < len(usr):
                if usr[i] == "help":
                    if i + 1< argc:
                        gethelp(usr[i+1] )
                        i +=1 
                    else:
                        gethelp()
                        # i += 1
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
                            print("please provide int")
                    else:
                        print("no index to sort on")
                elif usr[i] == "cmp":
                    if i + 3 < argc:
                        try:
                            bak()
                            ci = int(usr[i+1])
                            sgn = usr[i+2]
                            val = float(usr[i+3])
                            if ci >= ix:
                                print("index out of range")
                            if sgn == ">":
                                datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) > val]
                            elif sgn == "<":
                                datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) < val]
                            elif sgn == "=":
                                datas = [r for r in datas if float(''.join(c for c in r[ci] if c.isdigit() or c == '.')) == val]
                            else:
                                print("provide a valid comparison.")
                        except ValueError:
                            print("please use an integer.")
                elif usr[i] == "rev":
                    bak()
                    datas.reverse()
                elif usr[i] == "print":
                    widths = [ max(len(str(row[i])) for row in datas) for i in range(len(datas[0])) ]
                    for r in datas:
                        print(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(r)))
                elif usr[i] == "len":
                    print(f"len: {len(datas)}")
                elif usr[i] == "head":
                    print(", ".join(head))
                elif usr[i] == "quit":
                    print("goodbye :p")
                    return
                elif usr[i] == "cls":
                    idx, where = None, None
                    datas = copy.deepcopy(origin)
                elif usr[i] == "median":
                    if i + 1 < argc:
                        try:
                            mi = int(usr[i+1])
                        except:
                            print("please use an integer")
                            return
                    m = [float(''.join(c for c in n[mi] if c.isdigit() or c == ".")) for n in datas]
                    print(sum(m)/len(m))
                elif usr[i] == "last":
                    datas = copy.deepcopy(last)
                elif usr[i] == "res":
                    datas = copy.deepcopy(og)
                i += 1
        except Exception as e:
            print(f"\n\nERR: \n{e}\n")
###-------------------------------------------------------------------###

if __name__ == "__main__":
    ## INIT ONCE
    
    filename = input("CSV (comma delim)>> ")

    datas = getsdata(filename)
    head = datas[0]
    print(", ".join(head))
    datas = datas[1:]
    origin = copy.deepcopy(datas)
    idx, where, sort = None, None, None

    main()

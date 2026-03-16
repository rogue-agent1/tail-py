#!/usr/bin/env python3
"""Print last N lines of files."""
import sys,argparse,time
def main():
    p=argparse.ArgumentParser();p.add_argument("files",nargs="*");p.add_argument("-n",type=int,default=10)
    p.add_argument("-f","--follow",action="store_true")
    a=p.parse_args();files=a.files or [None]
    for f in files:
        if len(files)>1 and f: print(f"==> {f} <==")
        lines=(open(f) if f else sys.stdin).readlines()
        for line in lines[-a.n:]: print(line,end="")
    if a.follow and a.files:
        with open(a.files[0]) as fh:
            fh.seek(0,2)
            while True:
                line=fh.readline()
                if line: print(line,end="")
                else: time.sleep(0.1)
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Base32 encoder/decoder."""
import base64,sys,argparse
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encode");a.add_argument("input",nargs="?")
    a=sub.add_parser("decode");a.add_argument("input",nargs="?")
    args=p.parse_args()
    if args.cmd=="encode": print(base64.b32encode((args.input or sys.stdin.read()).encode()).decode())
    elif args.cmd=="decode": print(base64.b32decode((args.input or sys.stdin.read()).strip()).decode())
if __name__=="__main__": main()

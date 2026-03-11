#!/usr/bin/env python3
"""prefixlines - Add prefix/suffix to lines. Zero deps."""
import sys
def main():
    prefix=sys.argv[sys.argv.index('-p')+1] if '-p' in sys.argv else ''
    suffix=sys.argv[sys.argv.index('-s')+1] if '-s' in sys.argv else ''
    numbered='-n' in sys.argv
    for i,line in enumerate(sys.stdin,1):
        n=f'{i:>4}: ' if numbered else ''
        print(f'{n}{prefix}{line.rstrip()}{suffix}')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""jsonvalid - Validate JSON files. Zero deps."""
import sys,json
def main():
    files=sys.argv[1:] or['-']
    ok=err=0
    for f in files:
        try:
            src=sys.stdin if f=='-' else open(f)
            json.load(src);print(f'✓ {f}');ok+=1
        except json.JSONDecodeError as e:
            print(f'✗ {f}: {e}');err+=1
    if len(files)>1:print(f'\n{ok} valid, {err} invalid')
    sys.exit(1 if err else 0)
if __name__=='__main__':main()

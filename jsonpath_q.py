#!/usr/bin/env python3
"""jsonpath_q - Simple JSONPath query tool."""
import sys, json, re

def query(data, path):
    parts = path.strip('$.').split('.')
    results = [data]
    for part in parts:
        if not part: continue
        new = []
        m = re.match(r'(\w+)\[(\d+|\*)\]', part)
        if m:
            key, idx = m.group(1), m.group(2)
            for item in results:
                val = item.get(key, []) if isinstance(item, dict) else item
                if isinstance(val, list):
                    if idx == '*': new.extend(val)
                    else: new.append(val[int(idx)])
        elif part == '*':
            for item in results:
                if isinstance(item, dict): new.extend(item.values())
                elif isinstance(item, list): new.extend(item)
        else:
            for item in results:
                if isinstance(item, dict) and part in item:
                    new.append(item[part])
        results = new
    return results

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: jsonpath_q.py PATH [FILE] or pipe JSON\n  jsonpath_q.py '$.users[0].name' data.json"); return
    path = args[0]
    src = open(args[1]).read() if len(args) > 1 and not args[1].startswith('-') else sys.stdin.read()
    data = json.loads(src)
    results = query(data, path)
    for r in results:
        print(json.dumps(r, indent=2, ensure_ascii=False) if isinstance(r,(dict,list)) else r)

if __name__ == '__main__': main()

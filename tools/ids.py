#!/usr/bin/env python3
"""Give every quiz question a stable "id".

The app remembers which questions you have seen, answered wrongly or reported by
question id. Without a stored id the app derives one from the question text, so
any edit to the text (a typo fix, a renamed character) made the question look
brand new. Run this after adding questions; it only fills in missing ids and never
changes an existing one. The id equals the app's old text hash, so progress is kept.

  python3 tools/ids.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['gk', 'en', 'wf', 'rs', 'es', 'ar', 'sb', 'nw', 'nw-archive', 'pw']


def hid(s):
    """Same hash as the app's hid(): 31-based, 32-bit, base 36."""
    h = 0
    for ch in s:
        c = ord(ch)
        if c > 0xFFFF:  # JS charCodeAt(0) of an astral character is its high surrogate
            c = 0xD800 + ((c - 0x10000) >> 10)
        h = ((h * 31 + c + 2**31) % 2**32) - 2**31
    n = h % 2**32
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    out = ''
    while True:
        n, r = divmod(n, 36)
        out = digits[r] + out
        if n == 0:
            return out


def main():
    added = 0
    for f in FILES:
        p = os.path.join(ROOT, 'data', f + '.json')
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        seen = set()
        for q in d:
            if not q.get('id'):
                q['id'] = hid(q['q'] + (q.get('c') or ''))
                added += 1
            if q['id'] in seen:
                raise SystemExit(f'duplicate id {q["id"]} in {f}.json — two questions with the same text?')
            seen.add(q['id'])
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=0)
    print(f'ids added: {added}')


if __name__ == '__main__':
    main()

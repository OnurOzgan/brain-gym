#!/usr/bin/env python3
"""Help-language helper for Brain Gym.

The app UI stays English. Every explanation behind a "?" button has a Turkish
version stored next to the English text. Other help languages live in
data/i18n/<lang>.json as {"<exact English text>": "<translation>"}.

  python3 tools/i18n.py            # rebuild data/i18n/source.json and report coverage
  python3 tools/i18n.py missing fr [N]   # print up to N untranslated strings for one language (JSON {en: tr})
  python3 tools/i18n.py merge fr batch.json # add translations from batch.json ({en: translation}) to data/i18n/fr.json
  python3 tools/i18n.py prune      # drop keys that no longer exist in source.json from every language file

source.json maps each English string to its Turkish version, which translators can use as a second reference.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['fr', 'de', 'it', 'es']
# Data files with Turkish help only (no other help languages): the People & Work pack
SKIP = {'pw.json'}
PACK_MODS = {'pw', 'pc', 'ps', 'pd', 'pa', 'pt', 'pl', 'pv'}
TRC = set('ğışçöüĞİŞÇÖÜı')
SENT = re.compile(r'(?<=[.!?])\s+(?=[A-Z“‘"(0-9])')


def is_tr(s):
    return isinstance(s, str) and any(c in TRC for c in s)


def add(out, en, tr):
    if not isinstance(en, str):
        return
    en = en.strip()
    if en and len(en) > 1 and re.search('[A-Za-z]', en):
        out.setdefault(en, tr.strip() if isinstance(tr, str) else '')


def walk(x, out):
    if isinstance(x, dict):
        if 'tr' in x:
            for k in ('en', 'e', 'n', 't'):
                if isinstance(x.get(k), str):
                    add(out, x[k], x['tr'])
                    break
        for k, v in x.items():
            if isinstance(v, str) and isinstance(x.get(k + 'tr'), str):
                add(out, v, x[k + 'tr'])
            walk(v, out)
    elif isinstance(x, list):
        if all(isinstance(v, str) for v in x):
            for i in range(len(x) - 1):
                if is_tr(x[i + 1]) and not is_tr(x[i]):
                    add(out, x[i], x[i + 1])
        else:
            for v in x:
                walk(v, out)


EXTRA = [
    'Tip: chunk digits into groups of three, like a phone number (482-917).',
    'Three chunks are much easier to hold than nine single digits.',
    'You moved up — nice.',
    'When you continue, the text disappears and you’ll answer # questions from memory.',
    'Today’s puzzle still counts if you solve it.',
    'Two rules at once: the dot moves # square clockwise, and its colour changes in a fixed cycle.',
    'Two rules at once: the dot moves # squares clockwise, and its colour changes in a fixed cycle.',
    'The arrow turns #° clockwise each time.',
    'The arrow turns #° anticlockwise each time.',
    '# question is waiting and will come back tomorrow.',
    '# questions are waiting and will come back tomorrow.',
    'Each question comes back after #, #, #, # and # days as long as you keep getting it right — the gaps grow as the memory gets stronger.',
]

# ---- a small JavaScript lexer: finds string and template literals (templates may nest) ----
REGEX_PREV = set('(,=:[!&|?{};+-*%<>~^')


def lex(src):
    """Yield (line, kind, parts) — kind 's' for '..'/".." strings, 't' for templates.
    For templates, parts alternates text and expression source: [text, expr, text, ...]."""
    out = []
    n = len(src)

    def line_of(k):
        return src.count('\n', 0, k) + 1

    def scan(i, stop=None):
        depth = 0
        prev = ''
        while i < n:
            c = src[i]
            if stop and c == '}' and depth == 0:
                return i + 1
            if c in ' \t\r\n':
                i += 1
                continue
            if c == '/' and src.startswith('//', i):
                i = src.find('\n', i)
                i = n if i < 0 else i
                continue
            if c == '/' and src.startswith('/*', i):
                i = src.find('*/', i + 2) + 2
                continue
            if c == '/' and (prev == '' or prev in REGEX_PREV):
                i += 1
                cls = False
                while i < n:
                    ch = src[i]
                    if ch == '\\':
                        i += 2
                        continue
                    if ch == '[':
                        cls = True
                    elif ch == ']':
                        cls = False
                    elif ch == '/' and not cls:
                        break
                    elif ch == '\n':
                        break
                    i += 1
                i += 1
                prev = 'x'
                continue
            if c in '\'"':
                k = i + 1
                buf = []
                while k < n and src[k] != c:
                    if src[k] == '\\':
                        buf.append(src[k + 1])
                        k += 2
                        continue
                    if src[k] == '\n':
                        break
                    buf.append(src[k])
                    k += 1
                out.append((line_of(i), 's', [''.join(buf)]))
                i = k + 1
                prev = 'x'
                continue
            if c == '`':
                start = i
                k = i + 1
                parts = ['']
                while k < n and src[k] != '`':
                    if src[k] == '\\':
                        parts[-1] += src[k + 1]
                        k += 2
                        continue
                    if src.startswith('${', k):
                        e = scan(k + 2, stop=True)
                        parts.append(src[k + 2:e - 1])
                        parts.append('')
                        k = e
                        continue
                    parts[-1] += src[k]
                    k += 1
                out.append((line_of(start), 't', parts))
                i = k + 1
                prev = 'x'
                continue
            if c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
            prev = c if not (c.isalnum() or c in '_$') else 'x'
            if c in ')]':
                prev = 'x'
            i += 1
        return i

    scan(0)
    return out


def sentence_like(x):
    x = x.strip()
    return bool(re.match(r'[A-Z#“‘"0-9]', x)) and x[-1:] in '.!?)”' and len(x.split()) >= 3


def code_strings(out):
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    a = html.index('<script>') + 8
    js = html[a:html.index('</script>', a)]
    lits = lex(js)
    trlines = {ln for ln, kind, parts in lits if any(is_tr(x) for x in parts[::2])}
    for ln, kind, parts in lits:
        if not (ln in trlines or ln + 1 in trlines):
            continue
        texts = parts[::2]
        if any(is_tr(x) for x in texts):
            continue
        if kind == 's' or len(parts) == 1:
            s = texts[0]
            if sentence_like(s) and '<' not in s.replace('<b>', '').replace('</b>', '') and 'data-act' not in s:
                add(out, s, '')
            continue
        # template: numeric-looking gaps become '#'; gaps that produce text end the sentence
        sk = ''
        for k, x in enumerate(parts):
            if k % 2 == 0:
                sk += x
            elif re.search('[\'"`]', x):
                sk += '\x00'
            else:
                sk += '#'
        if '<' in sk.replace('<b>', '').replace('</b>', ''):
            continue
        sk = re.sub(r'\d+', '#', sk)
        for chunk in sk.split('\x00'):
            for piece in SENT.split(chunk.strip()):
                if sentence_like(piece) and re.search('[A-Za-z]{3}', piece):
                    add(out, piece, '')
    # Texts built at runtime from names. Digits are matched as '#', so one key covers every number.
    names = re.findall(r'^\s*(\w+):\{name:"([^"]+)"', js[js.index('const MODS='):js.index('};', js.index('const MODS='))], re.M)
    for key, nm in names:
        if key in PACK_MODS:
            continue
        add(out, f'Strongest: {nm} (#%).', '')
        add(out, f'Most room to grow: {nm} (#%).', '')
    for s in EXTRA:
        add(out, s, '')


def build():
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', '*.json'))):
        if os.path.basename(f) in SKIP:
            continue
        walk(json.load(open(f, encoding='utf-8')), out)
    code_strings(out)
    return out


def load(lang):
    p = os.path.join(ROOT, 'data', 'i18n', lang + '.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}


def main():
    src = build()
    os.makedirs(os.path.join(ROOT, 'data', 'i18n'), exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'report'
    if cmd == 'missing':
        d = load(sys.argv[2])
        lim = int(sys.argv[3]) if len(sys.argv) > 3 else None
        miss = [k for k in src if not d.get(k)][:lim]
        json.dump({k: src[k] for k in miss}, sys.stdout, ensure_ascii=False, indent=1)
        return
    if cmd == 'merge':
        lang, f = sys.argv[2], sys.argv[3]
        d = load(lang)
        new = json.load(open(f, encoding='utf-8'))
        ok = bad = 0
        for k, v in new.items():
            if k in src and isinstance(v, str) and v.strip():
                d[k] = v.strip()
                ok += 1
            else:
                bad += 1
        with open(os.path.join(ROOT, 'data', 'i18n', lang + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1, sort_keys=True)
            fh.write('\n')
        print(f'{lang}: merged {ok}, skipped {bad} (unknown key or empty)')
        return
    with open(os.path.join(ROOT, 'data', 'i18n', 'source.json'), 'w', encoding='utf-8') as f:
        json.dump(src, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    words = sum(len(k.split()) for k in src)
    print(f'source.json: {len(src)} strings, {words} words')
    for lang in LANGS:
        d = load(lang)
        miss = [k for k in src if not d.get(k)]
        stale = [k for k in d if k not in src]
        if cmd == 'prune' and stale:
            for k in stale:
                del d[k]
            with open(os.path.join(ROOT, 'data', 'i18n', lang + '.json'), 'w', encoding='utf-8') as f:
                json.dump(d, f, ensure_ascii=False, indent=1, sort_keys=True)
                f.write('\n')
        print(f'{lang}: {len(src) - len(miss)}/{len(src)} translated, {len(miss)} missing, {len(stale)} stale{" (pruned)" if cmd == "prune" and stale else ""}')


if __name__ == '__main__':
    main()

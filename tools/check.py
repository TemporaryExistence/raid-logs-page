#!/usr/bin/env python3
"""Is this repository in order? Every line it prints names a file and what is wrong with it. Run it before a commit.

  python3 tools/check.py

Python 3.8 or later, nothing to install. Each check is a function check_...() that yields sentences.
"""
import ipaddress, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICTURES = ('.png', '.jpg', '.jpeg', '.webp', '.gif', '.ico', '.woff', '.woff2')       # everything else is read, whatever it is called
BIG = 1000000                                                    # bytes: logs and databases do not belong here
SECRET = [('a GitHub token', r'\b(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{40,}'), ('a private key', r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), ('a signed token', r'\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}'),
          ('a key written out', r'''(?i)\b(?:client_secret|api_key|apikey|secret|password|token)\b["']?\s*[:=]\s*["'][A-Za-z0-9_\-./+]{16,}["']''')]
PRIVATE = [('a folder of somebody\'s computer', r'(?<![\w/])/(?:home|Users)/[A-Za-z0-9._-]+|[A-Za-z]:\\+Users\\+[^\\\s]+'), ('an e-mail address', r'\b[A-Za-z0-9._%+-]+@(?!example\.)[A-Za-z0-9-]+\.[A-Za-z]{2,}\b')]


def files():
    """Every file git would take."""
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True).stdout.split('\n')
    return [f for f in out if f and os.path.exists(os.path.join(ROOT, f))]


def text(f):
    with open(os.path.join(ROOT, f), encoding='utf-8', errors='replace') as h: return h.read()


def check_private():
    for f in files():
        if f == 'tools/check.py' or os.path.splitext(f)[1].lower() in PICTURES: continue
        for n, line in enumerate(text(f).split('\n'), 1):
            for what, pat in SECRET + PRIVATE:
                if any('SAMPLE' not in m.group(0) for m in re.finditer(pat, line)): yield '%s:%d holds %s' % (f, n, what)          # made-up keys of the trials say SAMPLE
            for ip in re.findall(r'(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])', line):
                try: a = ipaddress.ip_address(ip)
                except ValueError: continue
                if (a.is_private or a in ipaddress.ip_network('100.64.0.0/10')) and not a.is_loopback and not a.is_unspecified: yield '%s:%d holds a private address (%s)' % (f, n, ip)


def check_authors():
    """Commits that are not on the server yet: an address in them is as public as one in a file."""
    r = subprocess.run(['git', '-C', ROOT, 'log', '--format=%h %ae%n%h %ce', 'HEAD', '--not', '--remotes'], capture_output=True, text=True)
    for line in dict.fromkeys(r.stdout.split('\n')):
        h, _, mail = line.partition(' ')
        if mail and not mail.endswith('@users.noreply.github.com') and mail not in ('noreply@github.com', 'noreply@anthropic.com'): yield 'commit %s carries a private e-mail address: git config user.email with the no-reply address from github.com/settings/emails, then commit again' % h


def check_size():
    for f in files():
        if os.path.getsize(os.path.join(ROOT, f)) > BIG: yield '%s is larger than 1 MB: logs and databases stay on the server' % f


def check_flags():
    for folder, words in ((flags_py().OPEN, ('open', 'in work', 'question')), (flags_py().DONE, ('done', 'not done'))):
        for r in flags_py().every(folder):
            name = 'flags/%s/%s' % (os.path.basename(folder), r['file'])
            if len(r['text'].strip()) < 10: yield '%s is empty' % name
            if r['Element'] != 'new' and r['Element'] not in flags_py().elements(): yield '%s: there is no element "%s" (elements.md has the list, or write "new")' % (name, r['Element'])
            if r['Status'] not in words: yield '%s has the status "%s", which does not belong in that folder' % (name, r['Status'])


def flags_py():
    if os.path.join(ROOT, 'tools') not in sys.path: sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import flags; return flags


def check_layout():
    """Everything layout.json names exists, and no element is lost."""
    try: lay, ch = json.loads(text('layout.json')), json.loads(text('tools/choices.json'))
    except ValueError: return                                    # check_json says it
    known = flags_py().elements(); placed = [e for s in lay.get('sections', []) for e in s.get('elements', [])]
    for s in lay.get('sections', []):
        if not s.get('id') or not str(s.get('title', '')).strip(): yield 'layout.json: a section without id or title'
    for e in sorted({e for e in placed if placed.count(e) > 1}): yield 'layout.json: "%s" stands in two places' % e
    for e in placed:
        if e not in known: yield 'layout.json: there is no element "%s" (elements.md has the list)' % e
    for e in known:
        if e not in placed: yield 'layout.json: "%s" has no place in any section ("hidden": true takes it off the page)' % e
    for e, how in lay.get('elements', {}).items():
        if e not in known: yield 'layout.json: looks for "%s", which does not exist' % e; continue
        if 'title' in how and not str(how['title']).strip(): yield 'layout.json: "%s" has an empty title' % e
        if how.get('chart') and how['chart'] not in known[e]['charts']: yield 'layout.json: the chart "%s" does not fit "%s" (it takes: %s)' % (how['chart'], e, ', '.join(known[e]['charts']))
        for k in ('size', 'color'):
            if how.get(k) and how[k] not in ch[k]: yield 'layout.json: "%s" is no %s (there are: %s)' % (how[k], k, ', '.join(ch[k]))
        if 'rows' in how and not (isinstance(how['rows'], int) and 3 <= how['rows'] <= 50): yield 'layout.json: "rows" of "%s" is a number from 3 to 50' % e
        for k in how:
            if k not in ('title', 'note', 'for', 'chart', 'size', 'color', 'rows', 'hidden'): yield 'layout.json: "%s" of "%s" means nothing to the page' % (k, e)


def check_links():
    for f in files():
        if not f.endswith('.md'): continue
        for name in re.findall(r'\]\((?!https?:|#|mailto:)([^)#\s]+)', text(f)):
            if not os.path.exists(os.path.join(ROOT, os.path.dirname(f), name)): yield '%s links to %s, which is not there' % (f, name)


def check_json():
    for f in files():
        if f.endswith('.json'):
            try: json.loads(text(f))
            except ValueError as e: yield '%s cannot be read: %s' % (f, e)


def main():
    bad = 0; checks = [(k[6:], v) for k, v in sorted(globals().items()) if k.startswith('check_')]
    for name, fn in checks:
        found = list(dict.fromkeys(fn())); bad += len(found); print('%-8s %s' % (name, 'fine' if not found else '%d to fix' % len(found)))
        for line in found: print('    ' + line)
    print('All %d checks pass.' % len(checks) if not bad else '%d things to fix.' % bad); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())

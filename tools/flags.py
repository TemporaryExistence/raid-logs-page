#!/usr/bin/env python3
"""Flags: what should count something else on the page, or what is missing. They come from the page, from a chat, or from a person.

  python3 tools/flags.py                               the open ones, oldest first
  python3 tools/flags.py show ID
  python3 tools/flags.py new --element ID --old "title now" --new "title wanted" --note "what it should show"
  python3 tools/flags.py claim ID --by "name of the session"
  python3 tools/flags.py ask ID "a question to whoever filed it"
  python3 tools/flags.py done ID --what "what is different now"
  python3 tools/flags.py drop ID --why "why not"

ID may be shortened to any part of it that fits only one flag. Python 3.8 or later, nothing to install.
Any .md file in flags/open/ counts, also one with hardly any fields: what is missing is worked out from its name and its history.
"""
import argparse, datetime, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN, DONE = os.path.join(ROOT, 'flags', 'open'), os.path.join(ROOT, 'flags', 'done')
FIELDS = ('Flag', 'Element', 'Old title', 'New title', 'By', 'Filed', 'Status', 'Claimed by', 'Closed')
FREE_AGAIN = 3                                                  # days without news after which a claimed flag may be taken over


class Stop(Exception):
    """A clear no: what is wrong and what to do instead."""


def now(): return datetime.datetime.now(datetime.timezone.utc)
def stamp(t=None): return (t or now()).strftime('%Y-%m-%d %H:%M UTC')
def one_line(s): return re.sub(r'\s+', ' ', s or '').strip()


def read(path):
    with open(path, encoding='utf-8') as f: text = f.read()
    r = {k: (re.search(r'(?m)^[-*]? *%s: *(.*)$' % re.escape(k), text) or [None, ''])[1].strip() for k in FIELDS}
    name = os.path.basename(path)[:-3]; first = next((x.strip('# ').strip() for x in text.split('\n') if x.strip()), '')
    r['Flag'] = name; r['Element'] = r['Element'] or 'new'; r['Status'] = r['Status'] or 'open'; r['Filed'] = r['Filed'] or first_seen(path); r['New title'] = r['New title'] or first[:80]
    r.update(text=text, path=path, file=os.path.basename(path)); return r


def first_seen(path):
    """When a flag without a date came into the repository; for one that is not in it yet: when the file was written."""
    out = subprocess.run(['git', '-C', ROOT, 'log', '--diff-filter=A', '--format=%ct', '--', path], capture_output=True, text=True).stdout.split()
    return stamp(datetime.datetime.fromtimestamp(int(out[-1]) if out else os.path.getmtime(path), datetime.timezone.utc))


def write(path, text):
    with open(path + '.new', 'w', encoding='utf-8', newline='\n') as f: f.write(text)
    os.replace(path + '.new', path)


def field(text, name, value):
    line = '- %s: %s' % (name, one_line(value)); new, n = re.subn(r'(?m)^[-*]? *%s:.*$' % re.escape(name), lambda m: line, text, count=1)
    if n: return new
    at = re.search(r'(?m)^- [A-Z][A-Za-z ]*:.*\n(?!- )', text)                # after the last field there is, else under the first line
    if at: return text[:at.end()] + line + '\n' + text[at.end():]
    head, _, rest = text.partition('\n'); return head + '\n\n' + line + '\n' + ('' if rest.startswith('\n') else '\n') + rest


def elements():
    """The ids in elements.md, with the kinds of chart that fit each one."""
    with open(os.path.join(ROOT, 'elements.md'), encoding='utf-8') as f: rows = re.findall(r'(?m)^\| `([a-z0-9-]+)` \|.*\| ([a-z, -]*) \| (\d+) \|$', f.read())
    return {i: {'charts': [c.strip() for c in charts.split(',') if c.strip()], 'version': int(v)} for i, charts, v in rows}


def every(folder): return [read(os.path.join(folder, f)) for f in sorted(os.listdir(folder)) if f.endswith('.md')] if os.path.isdir(folder) else []


def pick(part):
    hits = [r for r in every(OPEN) if part.lower() in r['Flag'].lower()]
    if len(hits) == 1: return hits[0]
    if hits: raise Stop('%d open flags fit "%s": %s' % (len(hits), part, ', '.join(r['Flag'] for r in hits)))
    closed = [r for r in every(DONE) if part.lower() in r['Flag'].lower()]
    raise Stop('no open flag fits "%s"%s' % (part, ' (closed: %s)' % closed[0]['Flag'] if closed else ''))


def add(text, heading, line):
    """A dated line at the end of the part under that heading; the part is made when it is not there yet."""
    text = text.rstrip('\n') + '\n'; entry = '- %s: %s\n' % (stamp(), one_line(line)); at = re.search(r'(?m)^%s\n' % re.escape(heading), text)
    if not at: return text + '\n%s\n%s' % (heading, entry)
    end = re.search(r'(?m)^## ', text[at.end():]); cut = at.end() + end.start() if end else len(text)
    return text[:cut].rstrip('\n') + '\n' + entry + ('\n' + text[cut:] if end else '')


def age(r):
    try: t = datetime.datetime.strptime(r['Filed'], '%Y-%m-%d %H:%M UTC').replace(tzinfo=datetime.timezone.utc)
    except ValueError: return '?'
    d = (now() - t).days; return 'today' if d < 1 else '%d day%s' % (d, '' if d == 1 else 's')


def listing(args):
    rs = every(OPEN)
    if not rs: print('No open flags.'); return
    print('%d open flag%s:' % (len(rs), '' if len(rs) == 1 else 's'))
    for r in rs:
        idle = (now().timestamp() - os.path.getmtime(r['path'])) / 86400
        who = 'free' if not r['Claimed by'] else 'claimed by %s%s' % (r['Claimed by'], ', free again (no news for %d days)' % idle if idle > FREE_AGAIN else '')
        print('  %s  (%s, %s%s)\n      %s: %s"%s"' % (r['Flag'], age(r), who, ', a question is open' if r['Status'] == 'question' else '', r['Element'], '"%s" -> ' % r['Old title'] if r['Old title'] else '', r['New title']))
    print('Pick one: python3 tools/flags.py claim ID --by "name of the session"')


def new(args):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,60}', args.element): raise Stop('an element id has small letters, digits and hyphens: %s' % args.element)
    if args.element not in elements() and args.element != 'new': raise Stop('no element "%s" in elements.md (for something new: --element new)' % args.element)
    rid = 'F-%s-%s' % (now().strftime('%Y%m%d-%H%M'), args.element); path = os.path.join(OPEN, rid + '.md'); n = 2
    while os.path.exists(path): path = os.path.join(OPEN, '%s-%d.md' % (rid, n)); n += 1
    rid = os.path.basename(path)[:-3]; os.makedirs(OPEN, exist_ok=True)
    write(path, '# %s%s\n\n- Flag: %s\n- Element: %s\n- Old title: %s\n- New title: %s\n- By: %s\n- Filed: %s\n- Status: open\n- Claimed by:\n- Closed:\n\n## What it should show\n%s\n' % (
        one_line(args.old) + ' -> ' if args.old else '', one_line(args.new), rid, args.element, one_line(args.old), one_line(args.new), one_line(args.by), stamp(), (args.note or '(no note)').strip()))
    print('Filed: flags/open/%s.md' % rid)


def claim(args):
    r = pick(args.id); idle = (now().timestamp() - os.path.getmtime(r['path'])) / 86400
    if r['Claimed by'] and r['Claimed by'] != args.by and idle <= FREE_AGAIN: raise Stop('%s is claimed by %s' % (r['Flag'], r['Claimed by']))
    write(r['path'], add(field(field(r['text'], 'Claimed by', args.by), 'Status', 'in work'), '## History', 'claimed by %s' % args.by)); print('Yours: %s. Commit and push this, so that nobody else starts on it.' % r['Flag'])


def ask(args): r = pick(args.id); write(r['path'], add(field(r['text'], 'Status', 'question'), '## Questions and answers', args.question)); print('Noted in %s. It stays open.' % r['Flag'])


def close(args, status, said):
    r = pick(args.id); text = add(field(field(r['text'], 'Status', status), 'Closed', '%s: %s' % (stamp(), said)), '## History', '%s: %s' % (status, said))
    os.makedirs(DONE, exist_ok=True); to = os.path.join(DONE, r['file']); write(to, text); os.remove(r['path']); print('%s: %s (flags/done/)' % (status.capitalize(), r['Flag']))


def show(args): print(pick(args.id)['text'].rstrip('\n'))


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest='cmd'); ap.set_defaults(go=listing)
    p = sub.add_parser('list'); p.set_defaults(go=listing)
    p = sub.add_parser('show'); p.add_argument('id'); p.set_defaults(go=show)
    p = sub.add_parser('new'); p.add_argument('--element', required=True); p.add_argument('--old', default=''); p.add_argument('--new', required=True); p.add_argument('--note', default=''); p.add_argument('--by', default=''); p.set_defaults(go=new)
    p = sub.add_parser('claim'); p.add_argument('id'); p.add_argument('--by', required=True); p.set_defaults(go=claim)
    p = sub.add_parser('ask'); p.add_argument('id'); p.add_argument('question'); p.set_defaults(go=ask)
    p = sub.add_parser('done'); p.add_argument('id'); p.add_argument('--what', required=True); p.set_defaults(go=lambda a: close(a, 'done', a.what))
    p = sub.add_parser('drop'); p.add_argument('id'); p.add_argument('--why', required=True); p.set_defaults(go=lambda a: close(a, 'not done', a.why))
    args = ap.parse_args(argv)
    try: args.go(args); return 0
    except Stop as e: print('Stop: %s' % e, file=sys.stderr); return 1


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

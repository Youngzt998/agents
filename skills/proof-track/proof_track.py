#!/usr/bin/env python3
"""Progress table of a formal proof: weights that are split with the lemmas, credits that stay.

  proof_track.py [--dir D] proof <name> [--title T]     take on a final theorem
  proof_track.py [--dir D] add <id> (--proof <name> | --parent <id>) [--weight W] [--title T]
                                                         a sub-theorem, with its weight relative to its siblings
  proof_track.py [--dir D] weight <id> [--weight W] [--share S]
                                                         change a relative weight, or the share a split sub-theorem keeps
  proof_track.py [--dir D] top <name>                    the final theorem compiles from its first-level sub-theorems
  proof_track.py [--dir D] close <id>                    the proof assistant accepts the proof of the sub-theorem
                                                         (for a split one: its derivation from the next level)
  proof_track.py [--dir D] reopen <id>                   a closed proof no longer compiles
  proof_track.py [--dir D] retire <id>                   the sub-theorem leaves the split, with what it was split into
  proof_track.py [--dir D] final <name>                  the whole development builds with every sub-theorem closed
  proof_track.py [--dir D] table                         print the table

D is the tracking directory (default: $PROOF_TRACK_DIR, else ./proof-track). It holds units.json (the split and
the weights), ledger.jsonl (the credits, append-only), history.jsonl and the table PROGRESS.md.

Accounting, per final theorem (total 1): TOP for the final theorem derived from its first-level sub-theorems,
FINAL for the build with everything closed, the rest shared by the first-level sub-theorems in proportion to
their relative weights. A sub-theorem that is split keeps SHARE of its weight and passes the rest to the
sub-theorems it is split into, in proportion to their relative weights. A credit is appended to the ledger
when a proof is closed and stays there. The weights of the sub-theorems without a credit are rescaled so
that credited and uncredited weights sum to 1; the total of a final theorem therefore only grows.
"""
import argparse, fcntl, json, os, sys, time

TOP, FINAL, SHARE = 0.05, 0.02, 0.15

def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

def read_jsonl(path):
    rows = []
    if os.path.exists(path):
        with open(path) as f:
            rows = [json.loads(line) for line in f if line.strip()]
    return rows

def fail(msg):
    sys.stderr.write(msg + '\n'); sys.exit(1)

class Track:
    def __init__(self, d):
        self.d = d
        os.makedirs(d, exist_ok=True)
        self.lock = open(os.path.join(d, '.lock'), 'w')
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        self.units_path = os.path.join(d, 'units.json')
        self.st = {'proofs': {}, 'units': {}}
        if os.path.exists(self.units_path):
            with open(self.units_path) as f: self.st = json.load(f)

    def save(self):
        tmp = self.units_path + '.tmp'
        with open(tmp, 'w') as f: json.dump(self.st, f, indent=1)
        os.replace(tmp, self.units_path)

    def unit(self, i):
        u = self.st['units'].get(i)
        if u is None or u.get('retired'): fail('no such sub-theorem: ' + i)
        return u

    def proof(self, name):
        p = self.st['proofs'].get(name)
        if p is None: fail('no such final theorem: ' + name)
        return p

    def live(self, name):
        """The sub-theorems of a final theorem that are in the split, with the tree they form."""
        us = {i: u for i, u in self.st['units'].items() if u['proof'] == name and not u.get('retired')}
        kids = {}
        for i, u in us.items():
            if u.get('parent'): kids.setdefault(u['parent'], []).append(i)
        roots = [i for i, u in us.items() if not u.get('parent')]
        return us, kids, roots

    def settle(self):
        """Credit what is newly closed, record the totals, write the table. Returns the totals."""
        ledger_path = os.path.join(self.d, 'ledger.jsonl')
        ledger = read_jsonl(ledger_path)
        new = []; report = {}
        for name, pr in self.st['proofs'].items():
            us, kids, roots = self.live(name)
            credited = {}
            for e in ledger:
                if e['proof'] == name:
                    key = (e['kind'], e.get('id')); credited[key] = credited.get(key, 0.0) + e['amount']
            own = {}
            def alloc(ids, amount):
                tot = sum(us[i]['weight'] for i in ids) or 1.0
                for i in ids:
                    w = amount * us[i]['weight'] / tot
                    if kids.get(i):
                        sh = us[i].get('share', SHARE); own[i] = sh * w; alloc(kids[i], (1 - sh) * w)
                    else:
                        own[i] = w
            alloc(roots, 1.0 - TOP - FINAL)
            earned = sum(a for (k, _), a in credited.items() if k == 'unit')
            open_ids = [i for i in us if ('unit', i) not in credited]
            rest = sum(own[i] for i in open_ids)
            scale = (1.0 - TOP - FINAL - earned) / rest if rest > 1e-12 else 0.0
            def credit(kind, i, amount):
                credited[(kind, i)] = amount
                new.append({'proof': name, 'kind': kind, 'id': i, 'amount': amount, 'time': now()})
            for i in open_ids:
                if us[i]['state'] == 'closed': credit('unit', i, max(0.0, scale * own[i]))
            if pr.get('top') and ('top', None) not in credited: credit('top', None, TOP)
            if pr.get('final') and ('final', None) not in credited: credit('final', None, max(0.0, 1.0 - sum(credited.values())))
            rows = []
            def subtree(i):
                w = credited[('unit', i)] if ('unit', i) in credited else scale * own[i]
                e = credited.get(('unit', i), 0.0)
                for k in kids.get(i, []):
                    kw, ke = subtree(k); w += kw; e += ke
                return w, e
            def below(i):
                out = []
                for k in kids.get(i, []): out.append(k); out += below(k)
                return out
            def emit(i, depth):
                w, e = subtree(i); st = us[i]['state']
                if ('unit', i) in credited and st != 'closed': st = 'reopened'
                if kids.get(i):
                    d = below(i)
                    st = 'split: %d of %d closed' % (sum(us[x]['state'] == 'closed' for x in d), len(d)) + ('' if us[i]['state'] == 'closed' else ', own proof ' + st)
                rows.append((depth, i, us[i].get('title', ''), w, e, st))
                for k in kids.get(i, []): emit(k, depth + 1)
            for r in roots: emit(r, 0)
            report[name] = {'total': sum(credited.values()), 'rows': rows, 'top': credited.get(('top', None), 0.0),
                            'final': credited.get(('final', None), 0.0), 'title': pr.get('title', '')}
        if new:
            with open(ledger_path, 'a') as f:
                for e in new: f.write(json.dumps(e) + '\n')
        hist_path = os.path.join(self.d, 'history.jsonl')
        hist = read_jsonl(hist_path)
        cur = {n: round(report[n]['total'], 6) for n in report}
        if report and (not hist or any(abs(hist[-1]['totals'].get(n, -1.0) - cur[n]) > 1e-9 for n in cur)):
            row = {'time': now(), 'totals': cur}; hist.append(row)
            with open(hist_path, 'a') as f: f.write(json.dumps(row) + '\n')
        self.render(report, hist)
        return report

    def render(self, report, hist):
        pct = lambda x: '%.1f%%' % (100.0 * x)
        names = list(report)
        out = ['# Proof progress', '']
        if names:
            out += ['| time (UTC) | ' + ' | '.join(names) + ' |', '|---|' + '---|' * len(names)]
            hourly = {}
            for h in hist: hourly[h['time'][:13]] = h          # the last record of each hour
            for k in sorted(hourly):
                h = hourly[k]
                out.append('| %s | ' % h['time'][:16].replace('T', ' ') + ' | '.join(pct(h['totals'].get(n, 0.0)) for n in names) + ' |')
        for n in names:
            r = report[n]
            out += ['', '## %s: %s' % (n + (' (' + r['title'] + ')' if r['title'] else ''), pct(r['total'])), '',
                    '| sub-theorem | weight | proved | state |', '|---|---|---|---|',
                    '| final theorem from the sub-theorems below | %s | %s | %s |' % (pct(TOP), pct(r['top']), 'closed' if r['top'] else 'open')]
            for depth, i, title, w, e, st in r['rows']:
                out.append('| %s%s | %s | %s | %s |' % ('&nbsp;&nbsp;&nbsp;' * depth, (i + ' ' + title).strip().replace('|', '/'), pct(w), pct(e), st))
            out.append('| build of the whole development with every sub-theorem closed | %s | %s | %s |' % (pct(FINAL), pct(r['final']), 'closed' if r['final'] else 'open'))
        path = os.path.join(self.d, 'PROGRESS.md')
        with open(path + '.tmp', 'w') as f: f.write('\n'.join(out) + '\n')
        os.replace(path + '.tmp', path)

def main():
    ap = argparse.ArgumentParser(description='Progress table of a formal proof (see the top of this file).')
    ap.add_argument('--dir', default=os.environ.get('PROOF_TRACK_DIR', 'proof-track'))
    sub = ap.add_subparsers(dest='cmd'); sub.required = True
    a = sub.add_parser('proof'); a.add_argument('name'); a.add_argument('--title', default='')
    a = sub.add_parser('add'); a.add_argument('id'); a.add_argument('--proof'); a.add_argument('--parent')
    a.add_argument('--weight', type=float, default=1.0); a.add_argument('--title', default='')
    a = sub.add_parser('weight'); a.add_argument('id'); a.add_argument('--weight', type=float); a.add_argument('--share', type=float)
    for c in ('top', 'final'):
        a = sub.add_parser(c); a.add_argument('name')
    for c in ('close', 'reopen', 'retire'):
        a = sub.add_parser(c); a.add_argument('id')
    sub.add_parser('table')
    args = ap.parse_args()
    t = Track(args.dir); st = t.st
    if args.cmd == 'proof':
        st['proofs'].setdefault(args.name, {'top': False, 'final': False})
        if args.title: st['proofs'][args.name]['title'] = args.title
    elif args.cmd == 'add':
        if args.id in st['units']: fail('the identifier is in use (retired ones included): ' + args.id)
        if bool(args.proof) == bool(args.parent): fail('give --proof for a first-level sub-theorem, or --parent below')
        if not args.weight > 0: fail('a weight is a positive number')
        if args.parent: name = t.unit(args.parent)['proof']
        else: name = args.proof; t.proof(name)
        st['units'][args.id] = {'proof': name, 'parent': args.parent, 'weight': args.weight, 'title': args.title, 'state': 'open'}
    elif args.cmd == 'weight':
        u = t.unit(args.id)
        if args.weight is not None:
            if not args.weight > 0: fail('a weight is a positive number')
            u['weight'] = args.weight
        if args.share is not None:
            if not 0 <= args.share < 1: fail('the share lies in [0, 1)')
            u['share'] = args.share
    elif args.cmd == 'top':
        t.proof(args.name)['top'] = True
    elif args.cmd == 'final':
        p = t.proof(args.name); us, _, _ = t.live(args.name)
        still = [i for i, u in us.items() if u['state'] != 'closed']
        if still or not p.get('top') or not us:
            fail('not final yet: ' + (', '.join(still) + ' still open' if still else 'the final theorem is not derived from its sub-theorems yet'))
        p['final'] = True
    elif args.cmd == 'close':
        t.unit(args.id)['state'] = 'closed'
    elif args.cmd == 'reopen':
        t.unit(args.id)['state'] = 'open'
    elif args.cmd == 'retire':
        t.unit(args.id)
        gone = {args.id}; grew = True
        while grew:
            grew = False
            for i, u in st['units'].items():
                if u.get('parent') in gone and i not in gone: gone.add(i); grew = True
        for i in gone: st['units'][i]['retired'] = True
    t.save()
    report = t.settle()
    if args.cmd == 'table':
        with open(os.path.join(args.dir, 'PROGRESS.md')) as f: sys.stdout.write(f.read())
    else:
        print('  '.join('%s %.1f%%' % (n, 100.0 * r['total']) for n, r in report.items()))

if __name__ == '__main__':
    main()

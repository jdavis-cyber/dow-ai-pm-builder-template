#!/usr/bin/env python3
"""Aggregate factory run-result records into objective metrics (FO-2..FO-4).

Reads docs/verification/factory-runs/*-result.json and reports run counts,
violation counts, pass rate, accepted stories and their time per point. The pristine template has no records; that
state reports honestly as "no runs recorded yet" and exits 0.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RUNS_DIR = ROOT / 'docs/verification/factory-runs'


def collect(runs_dir=RUNS_DIR):
    records = []
    if not runs_dir.is_dir():
        return records
    for p in sorted(runs_dir.glob('*-result.json')):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as e:
            records.append({'file': p.name, 'parse_error': str(e)})
            continue
        if not isinstance(data, dict):
            records.append({'file': p.name, 'parse_error': 'not a run result'})
            continue
        data['file'] = p.name
        records.append(data)
    return records


def summarize(records):
    import user_stories
    parse_errors = [r for r in records if 'parse_error' in r]
    results = [r for r in records if 'parse_error' not in r
               and r.get('record_type') == 'factory-run-result']
    # Anything but a pass counts against the pass rate: a violation, or an
    # interrupted dispatch (AI-1163).
    # A refusal never reached an adapter, so it is reported but is not a run.
    refused = [r for r in results if str(r.get('outcome', '')).startswith('refused')]
    results = [r for r in results if r not in refused]
    blocked = [r for r in results if r.get('outcome') == 'blocked']
    passed = [r for r in results if r.get('outcome') == 'pass']
    violated = [r for r in results if r not in blocked and r not in passed]
    by_type = {}
    for r in violated:
        kind = str(r.get('outcome'))
        by_type[kind] = by_type.get(kind, 0) + 1
    return {
        'runs_recorded': len(results),
        'runs_passed': len(passed),
        'runs_blocked': len(blocked),
        'refused_before_start': len(refused),
        'runs_with_violations': len(violated),
        'violations_by_type': by_type,
        'pass_rate': (round(len(passed) / len(results), 4)
                      if results else None),
        'unreadable_records': [r['file'] for r in parse_errors],
        'violation_files': [{'file': r['file'], 'outcome': r.get('outcome')}
                            for r in violated],
        'stories': user_stories.summary(results),
    }


def main():
    records = collect()
    summary = summarize(records)
    print(json.dumps(summary, indent=2))
    if not records:
        print('no runs recorded yet — pristine template state', file=sys.stderr)
        return 0
    if summary['unreadable_records']:
        print('ERROR: unreadable run-result records', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    sys.dont_write_bytecode = True  # leave no __pycache__ behind in the project
    sys.pycache_prefix = '/dev/null'  # never run cached bytecode; see gatekeeper.py
    import safe_console
    safe_console.make_console_safe()
    sys.exit(main())

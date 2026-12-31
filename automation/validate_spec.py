#!/usr/bin/env python3
import argparse, pathlib, re, sys
PLACEHOLDER_RE = re.compile(r'(?<![!])\[[^\[\]]+\](?!\()')
REQUIRED_TEMPLATE_FIELDS = ['Project Name','Status','System Overview','Architecture Specification','Agent Work Packages']
# An instruction left in place although it was formatted as code.
CODE_INSTRUCTION_RE = re.compile(r'\[(?:Define|Describe|Inject|Insert|Specify|Fill in|e\.g\.)\s[^\[\]]*\]', re.IGNORECASE)
# The spec's own Status line, whose value is unresolved however it is formatted.
STATUS_LINE_RE = re.compile(r'(?:[-*+] )?[*_]{0,3}Status[*_]{0,3} ?:', re.IGNORECASE)
GAP_LABELS = ['Draft','Gap','Reference Needed','Not Authoritatively Mapped','Pending','N/A','Not Approved']
# Where a status label sits: the start of a line, list item, field value,
# table cell, bracket or slash-separated choice (optionally in bold).
LABEL_START = r'(?:^|[:|(\[/])\s*(?:[-*+]\s+)?(?:\*\*|__)?\s*'
# What may follow a label that is the whole value: the end of the line or of
# the cell, a closing bracket, another slash choice, or trailing punctuation.
BARE_END = r'(?:\*\*|__)?\s*(?:$|[|)\]/.,;])'
# What may follow a status label that carries a qualifier rather than prose:
# a separator and a reason ("Draft — awaiting review"), a version ("Draft
# v0.3") or a date ("Draft (2026-10-01)").
QUALIFIED_END = (r'(?:\*\*|__)?\s*(?:[:—–]|\s-\s|v\d+(?:\.\d+)*\b|\d+\.\d+(?:\.\d+)*\b|\(?\s*\d{4}-\d{2}-\d{2})')


def _status_label(words):
    """A label that counts only as the whole value or with a qualifier, never as
    the first word of a sentence ("Draft user stories from ...")."""
    return re.compile(LABEL_START + words + r'(?=' + BARE_END + '|' + QUALIFIED_END + ')', re.IGNORECASE)


# Words that keep "Gap <noun> ..." a placeholder ("Gap owner unknown").
GAP_UNRESOLVED_WORDS = r'(?:unknown|outstanding|open|unresolved|pending|missing|tbd|needed|undecided|unassigned)'
# Explicit unresolved labels, not ordinary prose such as "air gap", "gap
# analysis", "Draft user stories", "the drafting team" or "N/A because the
# system has no UI".
UNRESOLVED_LABEL_RES = [
    # "Gap" followed by a separator or closing bracket, in any case.
    re.compile(r'(?<!\w)(?<!air )gap(?:\s*[:—–-]|\s*\]|\s*\)|\s*$)', re.IGNORECASE),
    # A value that starts with "Gap" and says the gap is still open ("Gap owner unknown").
    re.compile(LABEL_START + r'gap\b(?:\s+\w+){0,3}?\s+' + GAP_UNRESOLVED_WORDS + r'\b', re.IGNORECASE),
    _status_label(r'draft'),
    _status_label(r'not\s+approved'),
    # "N/A" left as the whole answer. "N/A — reason" or "N/A because ..." is resolved.
    re.compile(r'(?<![\w/])N/A' + BARE_END, re.IGNORECASE),
    re.compile(r'Reference Needed|Not Authoritatively Mapped|Pending'),
]


def unresolved_label(line):
    """True when the line still carries an unresolved status label."""
    return any(rx.search(line) for rx in UNRESOLVED_LABEL_RES)


# Sections a locked spec must answer, by the start of their heading in the template.
LOCKED_SECTIONS = ['Purpose & Problem Statement', 'Target Users & Permissions', 'Success Metrics & Constraints',
                   'Technology Stack', 'Architecture Diagram', 'Non-Functional Requirements',
                   'Database Schema', 'API Endpoints', 'Component Interfaces']
TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / 'orchestration' / 'system-spec-template.md'


def _sections(txt):
    """Text under each heading, including the text under its own subheadings."""
    sections, open_headings, fenced = {}, [], False
    for line in txt.splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            continue  # the markers of a code block are not an answer
        heading = None if fenced else re.match(r'(#{1,6})\s+(.*)', line)
        if heading:
            level = len(heading.group(1))
            open_headings = [(n, text) for n, text in open_headings if n < level]
            open_headings.append((level, sections.setdefault(heading.group(2).strip().lower(), [])))
        elif line.strip() not in {'', '---'}:
            for _, text in open_headings:
                text.append(line.strip())
    return sections


def unanswered_sections(txt):
    """Required sections that are missing, empty, or still only the template's own text."""
    template = {line.strip() for line in TEMPLATE.read_text(encoding='utf-8').splitlines()}
    sections = _sections(txt)
    return [name for name in LOCKED_SECTIONS
            if not any(line not in template for title, lines in sections.items()
                       if title.startswith(name.lower()) for line in lines)]


def locked_problems(txt):
    """Lock readiness problems in a spec's text; empty when it can be locked."""
    template_placeholders = set(PLACEHOLDER_RE.findall(TEMPLATE.read_text(encoding='utf-8')))
    errors = [f"lock readiness: section '{name}' is missing or has no project content; "
              "answer it, or write N/A with the reason" for name in unanswered_sections(txt)]
    if not re.search(r'^\**Project Name\**:\**[ \t]*\S', txt, re.M):
        errors.append('lock readiness: Project Name is missing')
    import user_stories
    if user_stories.tracked(TEMPLATE.parent.parent):
        errors += [f'lock readiness: {p}' for p in user_stories.requirement_problems(txt)]
    fenced = False
    for i, line in enumerate(txt.splitlines(), 1):
        line = ' '.join(line.split())  # a long run of spaces must not slow the patterns down
        if line.startswith(('```', '~~~')):
            fenced = not fenced
        # Brackets and words inside code are content: a Mermaid node, a route
        # such as `[id]`, a status value such as `Pending`.
        # Formatting a template placeholder or the Status field as code doesn't answer it.
        code = [line] if fenced else [span.strip() for span in re.findall(r'`([^`]*)`', line)]
        status = not fenced and STATUS_LINE_RE.match(line)
        prose = '' if fenced else re.sub(r'`|\*\*|__', '', line) if status else re.sub(r'`[^`]*`', '', line)
        placeholder = (PLACEHOLDER_RE.search(re.sub(r'\[[xX]\]', '', prose))
                       # Inside a line of code, a short one such as [Date] can be a diagram node.
                       or any(c in template_placeholders or any(' ' in p and p in c for p in template_placeholders)
                              or (CODE_INSTRUCTION_RE.fullmatch if fenced else CODE_INSTRUCTION_RE.search)(c) for c in code))
        if placeholder or 'TBD' in line or 'TODO' in line:
            errors.append(f"lock readiness line {i}: unresolved placeholder/TBD/TODO")
        if unresolved_label(prose) or (status and re.search(r':\s*(?:draft|pending|not approved)\b', prose, re.IGNORECASE)):
            errors.append(f"lock readiness line {i}: unresolved status label remains")
    return errors

def validate(path, mode):
    p = pathlib.Path(path)
    if not p.exists():
        print(f"ERROR: Spec file not found: {p}")
        return False
    txt = p.read_text(encoding='utf-8')
    errors = []
    if mode == 'template':
        for field in REQUIRED_TEMPLATE_FIELDS:
            if field not in txt:
                errors.append(f"template integrity missing required field: {field}")
        if not PLACEHOLDER_RE.search(txt):
            errors.append('template integrity requires explicit placeholders')
    elif mode == 'draft':
        if not any(label in txt for label in GAP_LABELS):
            errors.append('draft completeness: unresolved values require an explicit Draft/Gap/Pending/Not Approved status label')
        for i, line in enumerate(txt.splitlines(), 1):
            if ('TBD' in line or 'TODO' in line) and not any(label in line for label in GAP_LABELS):
                errors.append(f"draft completeness line {i}: TBD/TODO requires explicit gap/status label")
    elif mode == 'locked':
        errors.extend(locked_problems(txt))
    if errors:
        print(f"--- SPEC VALIDATION FAILED ({mode}) for {p} ---")
        print('\n'.join(errors))
        return False
    print(f"+++ SPEC VALIDATION PASSED ({mode}) for {p} +++")
    return True

if __name__ == '__main__':
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    sys.dont_write_bytecode = True  # leave no __pycache__ behind in the project
    sys.pycache_prefix = '/dev/null'  # never run cached bytecode; see gatekeeper.py
    import safe_console
    safe_console.make_console_safe()
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['template','draft','locked'], default='locked')
    ap.add_argument('spec')
    ns = ap.parse_args()
    sys.exit(0 if validate(ns.spec, ns.mode) else 1)

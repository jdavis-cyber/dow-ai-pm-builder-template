#!/usr/bin/env python3
import json, pathlib, re, subprocess, sys, tempfile, shutil
ROOT=pathlib.Path(__file__).resolve().parent.parent
ACCOUNTABLE=["requirements-ba","user-story-ba","ui-ux-designer","architecture-se","database-engineer","backend-developer","frontend-developer","pipeline-devops","performance-devops","qa-engineer","automation-test-engineer","scrum-master","program-analyst","documentation-se","security-compliance-officer"]
TEXT_SUFFIXES={'.md','.py','.json','.toml','.yml','.yaml','.sh'}
SKIP_DIRS={'.git','graphify-out','.claude','.codex','node_modules','venv','env','.pytest_cache','htmlcov'}
def template_files(rel='.', root=ROOT):
    """Files that make up the template under ``rel``.

    In a git checkout only tracked files count, so a workstation with untracked
    local files validates exactly like a clean clone. Outside git (an exported
    copy) every file is considered, minus local tool/cache directories.
    """
    root=root.resolve()
    base=(root/rel).resolve()
    top=subprocess.run(['git','rev-parse','--show-toplevel'],cwd=root,capture_output=True,text=True)
    if top.returncode==0 and pathlib.Path(top.stdout.strip()).resolve()==root:
        listed=subprocess.run(['git','ls-files','-z','--',str(base)],cwd=root,capture_output=True,check=True)
        paths=[root/f for f in listed.stdout.decode().split('\0') if f]
    else:
        paths=[p for p in base.glob('**/*') if not (SKIP_DIRS & set(p.relative_to(root).parts))]
    return sorted(p for p in paths if p.is_file())
def run(cmd):
    r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,errors="replace")
    if r.returncode!=0: print(r.stdout+r.stderr)
    return r.returncode==0
def gate_form_problems(root=ROOT):
    """Every place a gate review disagrees with the forms the project really has.

    The gate folders give the six CPMAI phase names. Every form must use them,
    every document a gate asks for must name a form and section that exist, and
    the template index must list exactly the forms each gate uses.
    """
    problems=[]
    forms=root/'directives/templates'
    names={}
    folders=sorted(p.name for p in (root/'.governance/Phase_Gates').glob('Gate*') if p.is_dir())
    if [f[:6] for f in folders]!=[f'Gate{n}_' for n in range(1,7)]: return [f'gate folders are not the six CPMAI phases: {folders}']
    for folder in folders: names[int(folder[4])]=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',folder[6:])
    missing=[f'missing form: {f}' for f in ['phase-gate-review.md','TEMPLATE-INDEX.md'] if not (forms/f).is_file()]
    if missing: return missing
    numerals=dict(zip(['I','II','III','IV','V','VI'],range(1,7)))
    for path in template_files('directives/templates',root):
        if path.suffix!='.md' or path.parent!=forms.resolve(): continue
        # A name follows "Phase N" at the start of a line, cell, checkbox, bracket or quote; mid-sentence text and gate status are not names.
        for number,name in re.findall(r'(?m)(?:^(?:\d+\.)?[ #>*-]*|[|/["(\]] *\**)(?:CPMAI )?(?i:phase|gate) ([1-6]|IV|VI?|I{1,3})(?:\*\*)?(?:[ \t]+[-–—|][ \t]+|:[ \t]+|[ \t]+\()(?!(?:Approved|Conditionally|Not|Rejected|Pending|In Progress|Complete)\b)([A-Z][^\n|/()*"]*)',path.read_text(encoding="utf-8")):
            phase=numerals.get(number) or int(number)
            name=re.sub(r' (Gate|Deliverables|Acceptance Criteria)$','',name.strip())
            if name!=names[phase]: problems.append(f'{path.name} calls phase {phase} "{name}", not "{names[phase]}"')
    gate=(forms/'phase-gate-review.md').read_text(encoding="utf-8")
    index=(forms/'TEMPLATE-INDEX.md').read_text(encoding="utf-8")
    for phase,name in sorted(names.items()):
        for part in ['Gate','Acceptance Criteria']:
            if f'**PHASE {phase} - {name} {part}**' not in gate: problems.append(f'phase-gate-review.md has no "{part}" part for phase {phase}')
        table=re.search(rf'\*\*PHASE {phase} - {name} Deliverables\*\*\n\n((?:\|.*\n)+)',gate)
        listed=re.search(rf'^\| Gate {phase} — {name} \| (.*) \|$',index,re.M)
        if not table or not listed: problems.append(f'phase {phase} has no deliverables table or no line in TEMPLATE-INDEX.md'); continue
        used={'phase-gate-review.md'}
        for row in table[1].splitlines()[2:]:
            deliverable,source=[cell.strip() for cell in row.split('|')[1:3]]
            for citation in source.split('; '):
                cited=re.fullmatch(r'`([^`]+\.md)`(?: § (.+))?',citation)
                if not cited: problems.append(f'gate {phase} asks for "{deliverable}" without naming its form as `form.md` § Heading: {citation}'); continue
                file,section=cited.groups()
                used.add(file)
                form=(root if '/' in file else forms)/file
                if not form.is_file(): problems.append(f'gate {phase} "{deliverable}" names a missing form: {file}')
                elif section and not re.search(rf'^#+ {re.escape(section)}$',form.read_text(encoding="utf-8"),re.M):
                    problems.append(f'gate {phase} "{deliverable}" names a missing section: {file} § {section}')
        indexed=set(re.findall(r'`([^`]+)`',listed[1]))
        if used!=indexed: problems.append(f'gate {phase} and TEMPLATE-INDEX.md list different forms: {sorted(used^indexed)}')
    return problems
def main():
    ok=True
    souls=sorted(p.stem for p in template_files('.agent/souls') if p.suffix=='.md' and p.parent==ROOT/'.agent/souls')
    if souls!=sorted(ACCOUNTABLE): print('ERROR: SOUL roster mismatch', souls); ok=False
    roster=(ROOT/'.agent/AGENT-ROSTER.md').read_text(encoding="utf-8")
    for n in ACCOUNTABLE:
        if n not in roster: print('ERROR: roster missing '+n); ok=False
    cfg=json.loads((ROOT/'subagents/install-config.json').read_text(encoding="utf-8"))
    if cfg.get('accountable_agents')!=ACCOUNTABLE: print('ERROR: install-config accountable_agents mismatch'); ok=False
    if 'security-compliance-officer' not in cfg.get('mandatory_agents',[]): print('ERROR: security not mandatory'); ok=False
    if not (ROOT/'subagents/global/security-compliance-officer.toml').exists() or (ROOT/'subagents/dod-regulated/security-compliance-officer.toml').exists():
        print('ERROR: security-compliance-officer must be a global package (mandatory on every project), not a regulated overlay'); ok=False
    if 'security-compliance-officer' in cfg.get('regulated_overlays',[]): print('ERROR: security-compliance-officer listed as a conditional regulated overlay'); ok=False
    own=json.loads((ROOT/'subagents/specialization-ownership-map.json').read_text(encoding="utf-8"))
    tomls=sorted(str(p.relative_to(ROOT/'subagents')).replace('\\','/') for p in template_files('subagents/global/voltagent') if p.suffix=='.toml')
    missing=[t for t in tomls if t not in own]
    if missing: print('ERROR: ownership missing '+str(missing[:5])); ok=False
    for f in ['CLAUDE.md','CODEX.md','GEMINI.md']:
        txt=(ROOT/f).read_text(encoding="utf-8")
        if '15-agent' not in txt and '15 agent' not in txt.lower(): print('ERROR provider lacks 15-agent '+f); ok=False
        if 'Security & Compliance Officer' not in txt: print('ERROR provider lacks security '+f); ok=False
        if 'provider-neutral' not in txt or 'automation/governed_factory.py' not in txt: print('ERROR provider lacks governed factory startup '+f); ok=False
        if 'Protocal' in txt or ('Template Version ' + '3.0') in txt: print('ERROR stale provider text '+f); ok=False
    for rel in ['automation/governed_factory.py','automation/gatekeeper.py','factory.config.example.json']:
        if not (ROOT/rel).exists(): print('ERROR missing provider-neutral factory control '+rel); ok=False
    factory_sh=(ROOT/'automation/factory.sh').read_text(encoding="utf-8")
    if 'LLM_COMMAND' in factory_sh: print('ERROR factory.sh still hardcodes LLM_COMMAND assisted-mode control'); ok=False
    if 'FACTORY_ADAPTER' not in factory_sh or 'automation/governed_factory.py' not in factory_sh: print('ERROR factory.sh missing adapter dispatcher'); ok=False
    gf=(ROOT/'automation/governed_factory.py').read_text(encoding="utf-8")
    if 'Provider-neutral' not in gf and 'provider-neutral' not in gf: print('ERROR governed_factory missing provider-neutral contract'); ok=False
    if 'FACTORY_ADAPTER_COMMAND' not in gf: print('ERROR governed_factory missing shell adapter command hook'); ok=False
    gk=(ROOT/'automation/gatekeeper.py').read_text(encoding="utf-8")
    for token in ['implementation_authorized','external_tracker_writes_authorized','deployment_authorized','control_closure_authorized']:
        if token not in gk: print('ERROR gatekeeper missing authority token '+token); ok=False
    cfg_example=json.loads((ROOT/'factory.config.example.json').read_text(encoding="utf-8"))
    if not cfg_example.get('factory',{}).get('provider_neutral_contract'): print('ERROR factory config missing provider-neutral contract flag'); ok=False
    kickoff=ROOT/'KICKOFF.md'
    if not kickoff.exists():
        print('ERROR missing KICKOFF.md'); ok=False
    else:
        kt=kickoff.read_text(encoding="utf-8")
        for phrase in ['Start a new project from the DoW AI PM Builder Template and begin Sprint Zero.', 'canonical operator phrase', 'Sprint Zero / Phase 0', 'stop at Gate 1 readiness', 'The interview owns discovery details', 'project name/path', 'files, links', 'authority boundaries']:
            if phrase not in kt: print('ERROR KICKOFF.md missing '+phrase); ok=False
    provider_bodies={f:(ROOT/f).read_text(encoding="utf-8").split('\n',1)[1] for f in ['CLAUDE.md','CODEX.md','GEMINI.md']}
    if len(set(provider_bodies.values()))!=1: print('ERROR provider files out of sync (CLAUDE.md/CODEX.md/GEMINI.md must be identical below the title line)'); ok=False
    stale=['14 specialized' + ' agents','complete AI development team - ' + '14','Template Version ' + '3.0']
    for p in template_files():
        if p.suffix in TEXT_SUFFIXES:
            txt=p.read_text(errors='ignore', encoding="utf-8")
            for s in stale:
                if s in txt and p.name!='validate_template.py': print(f'ERROR stale string {s} in {p.relative_to(ROOT)}'); ok=False
    tmp_runtime = pathlib.Path(tempfile.mkdtemp(prefix='dow-template-runtime-'))
    try:
        ok = run([sys.executable,'automation/install_subagents.py','subagents/install-config.json',str(tmp_runtime)]) and ok
        ok = run([sys.executable,'automation/validate_runtime.py',str(tmp_runtime/'runtime-manifest.json')]) and ok
    finally:
        shutil.rmtree(tmp_runtime, ignore_errors=True)
    ok = run([sys.executable,'automation/vendor_digests.py','check']) and ok
    for p in sorted((ROOT/'subagents').rglob('*.toml')):
        if p.suffix=='.toml':
            for line in p.read_text(errors='ignore', encoding="utf-8").splitlines():
                if line.split('=',1)[0].strip() in {'model','model_reasoning_effort'} and '=' in line:
                    print(f'ERROR {p.relative_to(ROOT)} pins {line.strip()}; the operator chooses the model per session'); ok=False
                    break
    ok = run([sys.executable,'automation/validate_spec.py','--mode','template','orchestration/system-spec-template.md']) and ok
    ok = run([sys.executable,'automation/validate_tasks.py','orchestration/task-board-template.md']) and ok
    for problem in gate_form_problems(): print('ERROR '+problem); ok=False
    # Framework crosswalks and duplicate assurance records are optional
    # reference material, not executable template-integrity requirements.
    if not (ROOT/'automation/factory_metrics.py').exists(): print('ERROR missing factory_metrics.py'); ok=False
    security=ROOT/'SECURITY.md'
    if not security.exists() or 'Incident communication' not in security.read_text(encoding="utf-8"): print('ERROR SECURITY.md missing incident-communication path'); ok=False
    print('whole-template validation passed' if ok else 'whole-template validation failed')
    return 0 if ok else 1
if __name__ == '__main__':
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    sys.dont_write_bytecode = True  # leave no __pycache__ behind in the project
    sys.pycache_prefix = '/dev/null'  # never run cached bytecode; see gatekeeper.py
    import safe_console
    safe_console.make_console_safe()
    sys.exit(main())

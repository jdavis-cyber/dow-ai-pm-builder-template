import json, os, pathlib, re, subprocess, sys, tempfile, shutil, unittest
from urllib.parse import unquote, urlsplit
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'automation'))
from validate_template import gate_form_problems
ACCOUNTABLE=["requirements-ba","user-story-ba","ui-ux-designer","architecture-se","database-engineer","backend-developer","frontend-developer","pipeline-devops","performance-devops","qa-engineer","automation-test-engineer","scrum-master","program-analyst","documentation-se","security-compliance-officer"]
def run(*args, cwd=ROOT): return subprocess.run(args,cwd=cwd,capture_output=True,text=True)
class TemplateValidationTests(unittest.TestCase):
    def test_roster_and_souls(self):
        self.assertEqual(sorted(p.stem for p in (ROOT/'.agent/souls').glob('*.md')), sorted(ACCOUNTABLE))
        roster=(ROOT/'.agent/AGENT-ROSTER.md').read_text(encoding="utf-8")
        for a in ACCOUNTABLE: self.assertIn(a, roster)
    def test_runtime_install_and_validate(self):
        tmp=pathlib.Path(tempfile.mkdtemp())
        try:
            r=run(sys.executable,'automation/install_subagents.py','subagents/install-config.json',str(tmp)); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
            m=json.loads((tmp/'runtime-manifest.json').read_text(encoding="utf-8"))
            self.assertEqual([a['name'] for a in m['accountable_agents']], ACCOUNTABLE)
            self.assertTrue(next(a for a in m['accountable_agents'] if a['name']=='security-compliance-officer')['mandatory'])
            r=run(sys.executable,'automation/validate_runtime.py',str(tmp/'runtime-manifest.json')); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        finally: shutil.rmtree(tmp, ignore_errors=True)
    def test_specialization_ownership_covers_voltagent(self):
        own=json.loads((ROOT/'subagents/specialization-ownership-map.json').read_text(encoding="utf-8"))
        tomls=sorted(str(p.relative_to(ROOT/'subagents')).replace('\\','/') for p in (ROOT/'subagents/global/voltagent').glob('**/*.toml'))
        self.assertEqual(len(tomls),136); self.assertFalse([t for t in tomls if t not in own])
    def test_spec_modes_and_template_validator(self):
        self.assertEqual(run(sys.executable,'automation/validate_spec.py','--mode','template','orchestration/system-spec-template.md').returncode,0)
        self.assertEqual(run(sys.executable,'automation/validate_template.py').returncode,0)
    def test_kickoff_protocol_exists_and_is_operator_concise(self):
        kickoff=ROOT/'KICKOFF.md'
        self.assertTrue(kickoff.exists(), 'KICKOFF.md must be present at template root')
        txt=kickoff.read_text(encoding="utf-8")
        self.assertIn('Start a new project from the DoW AI PM Builder Template and begin Sprint Zero.', txt)
        self.assertNotIn('Start a new project from the DoW AI PM Builder Template.\n', txt)
        self.assertIn('canonical operator phrase', txt.lower())
        self.assertIn('Sprint Zero / Phase 0', txt)
        self.assertIn('stop at Gate 1 readiness', txt)
        self.assertIn('The interview owns discovery details', txt)
        self.assertIn('project name/path', txt)
        self.assertIn('files, links', txt)
        self.assertIn('authority boundaries', txt)
    def test_golden_path_smoke(self):
        with tempfile.TemporaryDirectory() as directory:
            live_anchors = pathlib.Path(directory) / "operator-chains"
            env = {**os.environ, "FACTORY_CHAIN_ANCHOR_DIR": str(live_anchors)}
            result = subprocess.run(
                [sys.executable, "automation/smoke_test_template.py"], cwd=ROOT,
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse(live_anchors.exists(), "smoke wrote to the operator's live chain store")

    def test_generated_maintenance_links_resolve(self):
        """Copied guidance must link to files delivered with the project."""
        with tempfile.TemporaryDirectory() as d:
            r = run(sys.executable, 'automation/init_project.py', 'link-check', d)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            project = pathlib.Path(d) / 'link-check'
            for rel in ['directives/factory-governance-scope.md',
                        'docs/handoff/documentation-map.md']:
                source = project / rel
                links = re.findall(r'\[[^\]]*\]\(([^)]+)\)', source.read_text(encoding="utf-8"))
                for link in links:
                    target = urlsplit(link)
                    if target.scheme or target.netloc or not target.path:
                        continue
                    resolved = (source.parent / unquote(target.path)).resolve()
                    with self.subTest(source=rel, link=link):
                        self.assertTrue(resolved.is_relative_to(project.resolve()))
                        self.assertTrue(resolved.is_file(), f'{rel}: missing {link}')

    def test_no_framework_mapping_documents_ship_in_the_template(self):
        """The repository holds no framework mappings or self-assessments."""
        self.assertFalse((ROOT / 'docs/governance-frameworks').exists())

    def test_gates_use_the_cpmai_phase_names_and_forms_that_exist(self):
        """A project manager can walk all six gates in a new project (KGS-1416)."""
        self.assertEqual(gate_form_problems(ROOT), [])
        with tempfile.TemporaryDirectory() as d:
            r = run(sys.executable, 'automation/init_project.py', 'gate-check', d)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(gate_form_problems(pathlib.Path(d) / 'gate-check'), [])

    def test_a_gate_that_disagrees_with_the_forms_is_reported(self):
        gate, index = 'phase-gate-review.md', 'TEMPLATE-INDEX.md'
        for name, old, new, expected in [
            (gate, 'Phase 2: Data Understanding', 'Phase 2: Data Management', 'calls phase 2 "Data Management"'),
            ('ccv-report.md', 'Phase V - Model Evaluation', 'Phase V - Compliance', 'calls phase 5 "Compliance"'),
            (gate, '`risk-register.md` § 5. Risk Register', 'risk register', 'without naming its form'),
            (gate, '`data-lineage-record.md`', '`data-lineage.md`', 'missing form: data-lineage.md'),
            (gate, '§ 6. Stakeholder Register', '§ 6. Stakeholders', 'missing section: governance-scope-statement.md'),
            (gate, '**PHASE 4 - Model Development Deliverables**', '', 'phase 4 has no deliverables table'),
            (gate, '**PHASE 4 - Model Development Acceptance Criteria**', '', 'no "Acceptance Criteria" part for phase 4'),
            (index, '`incident-response-plan.md`, ', '', "different forms: ['incident-response-plan.md']"),
            (gate, '`risk-register.md` § 5. Risk Register', '`risk-register.md` §5. Risk Register', 'without naming its form'),
            (gate, '`risk-register.md` § 5. Risk Register', '`risk-register.md` 99. Nope', 'without naming its form'),
            ('governance-scope-statement.md', '- [ ] Phase 5 - Model Evaluation', '- [ ] Phase 5 - Compliance', 'calls phase 5 "Compliance"'),
            ('ccv-report.md', 'Phase V - Model Evaluation', '(Phase V - Compliance)', 'calls phase 5 "Compliance"'),
            ('governance-scope-statement.md', '- [ ] Phase 5 - Model Evaluation', '1. Phase 5 - Compliance', 'calls phase 5 "Compliance"'),
            ('ccv-report.md', 'Phase V - Model Evaluation', 'Phase V – Compliance', 'calls phase 5 "Compliance"'),
            ('ccv-report.md', 'Phase V - Model Evaluation', 'Phase V (Compliance)', 'calls phase 5 "Compliance"'),
        ]:
            with self.subTest(expected=expected), tempfile.TemporaryDirectory() as d:
                copy = pathlib.Path(d)
                for part in ['directives/templates', '.governance/Phase_Gates', 'orchestration']:
                    shutil.copytree(ROOT / part, copy / part)
                form = copy / 'directives/templates' / name
                text = form.read_text(encoding="utf-8")
                self.assertIn(old, text)
                form.write_text(text.replace(old, new), encoding="utf-8")
                self.assertIn(expected, '\n'.join(gate_form_problems(copy)))

    def test_gate_check_reports_broken_layouts_and_ignores_ordinary_sentences(self):
        with tempfile.TemporaryDirectory() as d:
            copy = pathlib.Path(d)
            for part in ['directives/templates', '.governance/Phase_Gates', 'orchestration']:
                shutil.copytree(ROOT / part, copy / part)
            report = copy / 'directives/templates/ccv-report.md'
            report.write_text(report.read_text(encoding="utf-8") + '\nAt Gate 5: Approve the release.\n'
                              '| Gate 5 | Approved |\nGate 5: Not Approved\n| Gate 5 | In Progress |\n| Gate 5 | Not Started |\nGate 5: Complete\nGate 5: Rejected\n## Phase 5\n\n- Approve the release\n', encoding="utf-8")
            (copy / '.governance/Phase_Gates/Gate1_notes.md').write_text('notes', encoding="utf-8")
            self.assertEqual(gate_form_problems(copy), [])
            (copy / 'directives/templates/phase-gate-review.md').unlink()
            self.assertEqual(gate_form_problems(copy), ['missing form: phase-gate-review.md'])
            (copy / '.governance/Phase_Gates/GateX_Foo').mkdir()
            self.assertIn('not the six CPMAI phases', gate_form_problems(copy)[0])

    def test_optional_assurance_documents_do_not_gate_template_integrity(self):
        """An adopter can omit reference paperwork without breaking tooling."""
        with tempfile.TemporaryDirectory() as d:
            copy = pathlib.Path(d) / 'template'
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git', '.codex', '.claude', '__pycache__'))
            (copy / 'directives/templates/standards-crosswalk-matrix.md').write_text(
                '# Standards applicability\n\nNo framework selected for this test project.\n', encoding="utf-8")
            r = run(sys.executable, str(copy / 'automation/validate_template.py'), cwd=copy)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_missing_authority_control_still_fails_template_validation(self):
        """Optional paperwork must not make a missing runtime safeguard pass."""
        with tempfile.TemporaryDirectory() as d:
            copy = pathlib.Path(d) / 'template'
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git', '.codex', '.claude', '__pycache__'))
            gatekeeper = copy / 'automation/gatekeeper.py'
            gatekeeper.write_text(gatekeeper.read_text(encoding="utf-8").replace(
                'deployment_authorized', 'deployment_control_removed_for_test'), encoding="utf-8")
            r = run(sys.executable, str(copy / 'automation/validate_template.py'), cwd=copy)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn('gatekeeper missing authority token deployment_authorized', r.stdout)
    def _clean_clone(self, d):
        """A fresh repository holding the template's files, as a clean clone would."""
        clone = pathlib.Path(d) / 'clone'
        shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns('.git', '.codex', '.claude', '__pycache__', '.pytest_cache'))
        env = ['-c', 'user.name=fixture', '-c', 'user.email=fixture@example.invalid']
        for args in (['init', '-q'], ['add', '-A'], [*env, 'commit', '-qm', 'fixture']):
            r = run('git', *args, cwd=clone)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return clone

    def test_untracked_files_do_not_change_validation(self):
        """A workstation's untracked files must not make it disagree with a clean clone."""
        with tempfile.TemporaryDirectory() as d:
            clone = self._clean_clone(d)
            (clone / 'scratch-notes.md').write_text('complete AI development team - ' + '14\n', encoding="utf-8")
            (clone / '.agent/souls/local-experiment.md').write_text('# untracked local soul\n', encoding="utf-8")
            (clone / 'directives/templates/local-notes.md').write_text('# Phase 2: Data Management\n', encoding="utf-8")
            r = run(sys.executable, 'automation/validate_template.py', cwd=clone)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_tracked_stale_text_still_fails_validation(self):
        with tempfile.TemporaryDirectory() as d:
            clone = self._clean_clone(d)
            (clone / 'scratch-notes.md').write_text('complete AI development team - ' + '14\n', encoding="utf-8")
            r = run('git', 'add', 'scratch-notes.md', cwd=clone)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            r = run(sys.executable, 'automation/validate_template.py', cwd=clone)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn('stale string', r.stdout)

    def test_ci_installs_hash_pinned_test_runner(self):
        workflow = (ROOT / '.github/workflows/validate.yml').read_text(encoding="utf-8")
        self.assertIn('--require-hashes -r requirements-ci.txt', workflow)
        self.assertNotRegex(workflow, r'pip install pytest\b')
        self.assertRegex((ROOT / 'requirements-ci.txt').read_text(encoding="utf-8"), r'(?m)^pytest==\S+ \\$')
        for uses in re.findall(r'uses:\s*(\S+)', workflow):
            with self.subTest(action=uses):
                self.assertRegex(uses, r'@[0-9a-f]{40}$')
    def test_agent_packages_do_not_pin_a_model(self):
        """The operator picks model and effort per session, not the packages."""
        with tempfile.TemporaryDirectory() as d:
            copy = pathlib.Path(d) / 'template'
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git', '.codex', '.claude', '__pycache__'))
            r = run(sys.executable, str(copy / 'automation/validate_template.py'), cwd=copy)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            pkg = copy / 'subagents/global/requirements-ba.toml'
            pkg.write_text('model = "gpt-old"\n' + pkg.read_text(encoding="utf-8"), encoding="utf-8")
            r = run(sys.executable, str(copy / 'automation/validate_template.py'), cwd=copy)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn('pins model = "gpt-old"', r.stdout)
if __name__=='__main__': unittest.main()

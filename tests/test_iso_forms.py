"""The ISO forms list every real control, once, with its real title (KGS-1415).

The lists below carry control numbers and titles only, typed from ISO/IEC
42001:2023, ISO/IEC 27001:2022 and ISO/IEC 27701:2025. They are the reference
the forms are checked against, so change one only with the standard in hand.
"""
import pathlib, re, subprocess, sys, tempfile, tomllib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
FORMS = ROOT / 'directives/templates'
ISO_42001 = {
    'A.2.2': 'AI policy',
    'A.2.3': 'Alignment with other organizational policies',
    'A.2.4': 'Review of the AI policy',
    'A.3.2': 'AI roles and responsibilities',
    'A.3.3': 'Reporting of concerns',
    'A.4.2': 'Resource documentation',
    'A.4.3': 'Data resources',
    'A.4.4': 'Tooling resources',
    'A.4.5': 'System and computing resources',
    'A.4.6': 'Human resources',
    'A.5.2': 'AI system impact assessment process',
    'A.5.3': 'Documentation of AI system impact assessments',
    'A.5.4': 'Assessing AI system impact on individuals or groups of individuals',
    'A.5.5': 'Assessing societal impacts of AI systems',
    'A.6.1.2': 'Objectives for responsible development of AI system',
    'A.6.1.3': 'Processes for responsible AI system design and development',
    'A.6.2.2': 'AI system requirements and specification',
    'A.6.2.3': 'Documentation of AI system design and development',
    'A.6.2.4': 'AI system verification and validation',
    'A.6.2.5': 'AI system deployment',
    'A.6.2.6': 'AI system operation and monitoring',
    'A.6.2.7': 'AI system technical documentation',
    'A.6.2.8': 'AI system recording of event logs',
    'A.7.2': 'Data for development and enhancement of AI system',
    'A.7.3': 'Acquisition of data',
    'A.7.4': 'Quality of data for AI systems',
    'A.7.5': 'Data provenance',
    'A.7.6': 'Data preparation',
    'A.8.2': 'System documentation and information for users',
    'A.8.3': 'External reporting',
    'A.8.4': 'Communication of incidents',
    'A.8.5': 'Information for interested parties',
    'A.9.2': 'Processes for responsible use of AI systems',
    'A.9.3': 'Objectives for responsible use of AI system',
    'A.9.4': 'Intended use of the AI system',
    'A.10.2': 'Allocating responsibilities',
    'A.10.3': 'Suppliers',
    'A.10.4': 'Customers',
}
ISO_27001 = {
    '5.1': 'Policies for information security',
    '5.2': 'Information security roles and responsibilities',
    '5.3': 'Segregation of duties',
    '5.4': 'Management responsibilities',
    '5.5': 'Contact with authorities',
    '5.6': 'Contact with special interest groups',
    '5.7': 'Threat intelligence',
    '5.8': 'Information security in project management',
    '5.9': 'Inventory of information and other associated assets',
    '5.10': 'Acceptable use of information and other associated assets',
    '5.11': 'Return of assets',
    '5.12': 'Classification of information',
    '5.13': 'Labelling of information',
    '5.14': 'Information transfer',
    '5.15': 'Access control',
    '5.16': 'Identity management',
    '5.17': 'Authentication information',
    '5.18': 'Access rights',
    '5.19': 'Information security in supplier relationships',
    '5.20': 'Addressing information security within supplier agreements',
    '5.21': 'Managing information security in the information and communication technology (ICT) supply chain',
    '5.22': 'Monitoring, review and change management of supplier services',
    '5.23': 'Information security for use of cloud services',
    '5.24': 'Information security incident management planning and preparation',
    '5.25': 'Assessment and decision on information security events',
    '5.26': 'Response to information security incidents',
    '5.27': 'Learning from information security incidents',
    '5.28': 'Collection of evidence',
    '5.29': 'Information security during disruption',
    '5.30': 'ICT readiness for business continuity',
    '5.31': 'Legal, statutory, regulatory and contractual requirements',
    '5.32': 'Intellectual property rights',
    '5.33': 'Protection of records',
    '5.34': 'Privacy and protection of personal identifiable information (PII)',
    '5.35': 'Independent review of information security',
    '5.36': 'Compliance with policies, rules and standards for information security',
    '5.37': 'Documented operating procedures',
    '6.1': 'Screening',
    '6.2': 'Terms and conditions of employment',
    '6.3': 'Information security awareness, education and training',
    '6.4': 'Disciplinary process',
    '6.5': 'Responsibilities after termination or change of employment',
    '6.6': 'Confidentiality or non-disclosure agreements',
    '6.7': 'Remote working',
    '6.8': 'Information security event reporting',
    '7.1': 'Physical security perimeters',
    '7.2': 'Physical entry',
    '7.3': 'Securing offices, rooms and facilities',
    '7.4': 'Physical security monitoring',
    '7.5': 'Protecting against physical and environmental threats',
    '7.6': 'Working in secure areas',
    '7.7': 'Clear desk and clear screen',
    '7.8': 'Equipment siting and protection',
    '7.9': 'Security of assets off-premises',
    '7.10': 'Storage media',
    '7.11': 'Supporting utilities',
    '7.12': 'Cabling security',
    '7.13': 'Equipment maintenance',
    '7.14': 'Secure disposal or re-use of equipment',
    '8.1': 'User end point devices',
    '8.2': 'Privileged access rights',
    '8.3': 'Information access restriction',
    '8.4': 'Access to source code',
    '8.5': 'Secure authentication',
    '8.6': 'Capacity management',
    '8.7': 'Protection against malware',
    '8.8': 'Management of technical vulnerabilities',
    '8.9': 'Configuration management',
    '8.10': 'Information deletion',
    '8.11': 'Data masking',
    '8.12': 'Data leakage prevention',
    '8.13': 'Information backup',
    '8.14': 'Redundancy of information processing facilities',
    '8.15': 'Logging',
    '8.16': 'Monitoring activities',
    '8.17': 'Clock synchronization',
    '8.18': 'Use of privileged utility programs',
    '8.19': 'Installation of software on operational systems',
    '8.20': 'Networks security',
    '8.21': 'Security of network services',
    '8.22': 'Segregation of networks',
    '8.23': 'Web filtering',
    '8.24': 'Use of cryptography',
    '8.25': 'Secure development life cycle',
    '8.26': 'Application security requirements',
    '8.27': 'Secure system architecture and engineering principles',
    '8.28': 'Secure coding',
    '8.29': 'Security testing in development and acceptance',
    '8.30': 'Outsourced development',
    '8.31': 'Separation of development, test and production environments',
    '8.32': 'Change management',
    '8.33': 'Test information',
    '8.34': 'Protection of information systems during audit testing',
}
ISO_27701 = {
    'A.1.2.2': 'Identify and document purpose',
    'A.1.2.3': 'Identify lawful basis',
    'A.1.2.4': 'Determine when and how consent is to be obtained',
    'A.1.2.5': 'Obtain and record consent',
    'A.1.2.6': 'Privacy impact assessment',
    'A.1.2.7': 'Contracts with PII processors',
    'A.1.2.8': 'Joint PII controller',
    'A.1.2.9': 'Records related to processing PII',
    'A.1.3.2': 'Determining and fulfilling obligations to PII principals',
    'A.1.3.3': 'Determining information for PII principals',
    'A.1.3.4': 'Providing information to PII principals',
    'A.1.3.5': 'Providing mechanism to modify or withdraw consent',
    'A.1.3.6': 'Providing mechanism to object to PII processing',
    'A.1.3.7': 'Access, correction or erasure',
    'A.1.3.8': "PII controllers' obligations to inform third parties",
    'A.1.3.9': 'Providing copy of PII processed',
    'A.1.3.10': 'Handling requests',
    'A.1.3.11': 'Automated decision making',
    'A.1.4.2': 'Limit collection',
    'A.1.4.3': 'Limit processing',
    'A.1.4.4': 'Accuracy and quality',
    'A.1.4.5': 'PII minimization objectives',
    'A.1.4.6': 'PII de-identification and deletion at the end of processing',
    'A.1.4.7': 'Temporary files',
    'A.1.4.8': 'Retention',
    'A.1.4.9': 'Disposal',
    'A.1.4.10': 'PII transmission controls',
    'A.1.5.2': 'Identify basis for PII transfer between jurisdictions',
    'A.1.5.3': 'Countries and international organizations to which PII can be transferred',
    'A.1.5.4': 'Records of transfer of PII',
    'A.1.5.5': 'Records of PII disclosure to third parties',
    'A.2.2.2': 'Customer agreement',
    'A.2.2.3': "Organization's purposes",
    'A.2.2.4': 'Marketing and advertising use',
    'A.2.2.5': 'Infringing instruction',
    'A.2.2.6': 'Customer obligations',
    'A.2.2.7': 'Records related to processing PII',
    'A.2.3.2': 'Comply with obligations to PII principals',
    'A.2.4.2': 'Temporary files',
    'A.2.4.3': 'Return, transfer or disposal of PII',
    'A.2.4.4': 'PII transmission controls',
    'A.2.5.2': 'Basis for PII transfer between jurisdictions',
    'A.2.5.3': 'Countries and international organizations to which PII can be transferred',
    'A.2.5.4': 'Records of PII disclosures to third parties',
    'A.2.5.5': 'Notification of PII disclosure requests',
    'A.2.5.6': 'Legally binding PII disclosures',
    'A.2.5.7': 'Disclosure of subcontractors used to process PII',
    'A.2.5.8': 'Engagement of a subcontractor to process PII',
    'A.2.5.9': 'Change of subcontractor to process PII',
    'A.3.3': 'Policies for information security',
    'A.3.4': 'Information security roles and responsibilities',
    'A.3.5': 'Classification of information',
    'A.3.6': 'Labelling of information',
    'A.3.7': 'Information transfer',
    'A.3.8': 'Identity management',
    'A.3.9': 'Access rights',
    'A.3.10': 'Addressing information security within supplier agreements',
    'A.3.11': 'Information security incident management planning and preparation',
    'A.3.12': 'Response to information security incidents',
    'A.3.13': 'Legal, statutory, regulatory and contractual requirements',
    'A.3.14': 'Protection of records',
    'A.3.15': 'Independent review of information security',
    'A.3.16': 'Compliance with policies, rules and standards for information security',
    'A.3.17': 'Information security awareness, education and training',
    'A.3.18': 'Confidentiality or non-disclosure agreements',
    'A.3.19': 'Clear desk and clear screen',
    'A.3.20': 'Storage media',
    'A.3.21': 'Secure disposal or re-use of equipment',
    'A.3.22': 'User endpoint devices',
    'A.3.23': 'Secure authentication',
    'A.3.24': 'Information backup',
    'A.3.25': 'Logging',
    'A.3.26': 'Use of cryptography',
    'A.3.27': 'Secure development life cycle',
    'A.3.28': 'Application security requirements',
    'A.3.29': 'Secure system architecture and engineering principles',
    'A.3.30': 'Outsourced development',
    'A.3.31': 'Test information',
}
SECTIONS_42001 = {'A.2', 'A.3', 'A.4', 'A.5', 'A.6', 'A.6.1', 'A.6.2', 'A.7', 'A.8', 'A.9', 'A.10'}
# The agreed split: who meets each control. Every control not named here is the company's.
BUILDER_42001 = 'A.3.2 A.4.4 A.6.1.3 A.6.2.4 A.6.2.5 A.6.2.8 A.9.2'.split()
COMPANY_42001 = 'A.2.2 A.2.3 A.2.4 A.3.3 A.4.6 A.5.2 A.6.1.2 A.9.3 A.10.3'.split()
BUILDER_27001 = '5.3 5.8 5.37 8.4 8.8 8.9 8.25 8.28 8.29 8.32'.split()
PROJECT_27001 = ('5.9 5.12 5.13 5.14 5.15 5.17 5.18 5.21 5.23 5.31 5.32 5.34 8.2 8.3 8.5 8.6 8.10 8.11 8.12 '
                 '8.13 8.14 8.15 8.16 8.24 8.26 8.27 8.30 8.31 8.33').split()
COMPANY_27701 = 'A.3.3 A.3.4 A.3.8 A.3.10 A.3.11 A.3.12'.split() + [f'A.3.{n}' for n in range(14, 23)]
SOA = {'statement-of-applicability.md': ISO_42001, 'statement-of-applicability-iso27001.md': ISO_27001,
       'statement-of-applicability-iso27701.md': ISO_27701}
STATES = {'In place', 'Partly in place', 'Planned'}


def control_rows(text):
    """(number, title, met by, applicable, state, ..., record) for each control line."""
    rows = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        if re.fullmatch(r'(?:A\.)?\d+(?:\.\d+)+', cells[0]) and len(cells) >= 6:
            rows.append(cells)
    return rows


def bad_records(record, root=ROOT):
    """Parts of a record cell that name no real form, section or file."""
    bad = []
    for part in record.split('; '):
        if part.startswith('No form yet: ') or part == "[Link to the company's own record]":
            continue
        cited = re.fullmatch(r'`([^`]+)`(?: § (.+))?', part)
        if not cited:
            bad.append(part)
            continue
        name, section = cited.groups()
        path = root / name if '/' in name or not (root / 'directives/templates' / name).exists() else root / 'directives/templates' / name
        if not path.is_file():
            bad.append(part)
        elif section and not re.search(rf'^#+ {re.escape(section)}$', path.read_text(encoding='utf-8'), re.M):
            bad.append(part)
    return bad


def bad_citations(text):
    """ISO citations in ``text`` that do not exist in the standard, with the wrong title or year."""
    bad = []
    for line in text.splitlines():
        if re.search(r'42001:(?!2023)\d{4}|27001:(?!2022)\d{4}|27701:(?!2025)\d{4}|9001:(?!2026)\d{4}', line):
            bad.append(line.strip())
        mentions = '42001' in line
        if mentions and re.search(r'(?<![\w.])A\.\d', line) and '27701' not in line:
            for number, title in re.findall(r'(?<![\w.])(A\.\d+(?:\.\d+)*)(?: \(([^)]*)\))?', line):
                if number not in ISO_42001 and number not in SECTIONS_42001:
                    bad.append(f'{number}: {line.strip()[:120]}')
                elif title and number in ISO_42001 and title != ISO_42001[number]:
                    bad.append(f'{number} is "{ISO_42001[number]}", not "{title}"')
        for number, title in re.findall(r'27001 (\d+\.\d+) \(([^)]*)\)', line):
            if ISO_27001.get(number) != title:
                bad.append(f'ISO 27001 {number} ({title})')
    return bad


class IsoFormTests(unittest.TestCase):
    def read(self, name):
        return (FORMS / name).read_text(encoding='utf-8')

    def test_control_counts_match_the_standards(self):
        self.assertEqual([len(c) for c in (ISO_42001, ISO_27001, ISO_27701)], [38, 93, 78])

    def test_each_form_lists_every_control_once_with_its_title(self):
        for name, controls in SOA.items():
            with self.subTest(form=name):
                text = self.read(name)
                if name == 'statement-of-applicability.md':
                    text = text[text.index('## 3.'):text.index('## 4.')]
                self.assertEqual([(r[0], r[1]) for r in control_rows(text)], list(controls.items()))

    def test_every_control_says_who_meets_it_and_what_proves_it(self):
        """A control with no owner, state or record could be claimed without proof."""
        for name in SOA:
            for row in control_rows(self.read(name)):
                with self.subTest(form=name, control=row[0]):
                    self.assertIn(row[2], {'Builder', 'Company', 'Project'})
                    self.assertEqual(row[3], 'Yes')
                    if row[2] == 'Builder':
                        self.assertIn(row[4], STATES)
                    else:
                        self.assertEqual(row[4], '[In place / Partly in place / Planned]')
                    self.assertEqual(bad_records(row[-1]), [])
                    if 'No form yet' in row[-1]:
                        self.assertNotEqual(row[4], 'In place')
                    self.assertEqual(row[2] == 'Company', row[-1] == "[Link to the company's own record]")

    def test_who_meets_each_control_is_the_agreed_split(self):
        by = {name: {r[0]: r[2] for r in control_rows(self.read(name))} for name in SOA}
        a, b, c = by.values()
        self.assertEqual([k for k in a if a[k] == 'Builder'], BUILDER_42001)
        self.assertEqual([k for k in a if a[k] == 'Company'], COMPANY_42001)
        self.assertEqual([k for k in b if b[k] == 'Builder'], BUILDER_27001)
        self.assertEqual([k for k in b if b[k] == 'Project'], PROJECT_27001)
        self.assertEqual([k for k in c if c[k] == 'Builder'], ['A.3.27'])
        self.assertEqual([k for k in c if c[k] == 'Company'], COMPANY_27701)

    def test_shared_privacy_controls_point_to_the_same_iso_27001_control(self):
        security = {r[0]: r for r in control_rows(self.read('statement-of-applicability-iso27001.md'))}
        shared = [r for r in control_rows(self.read('statement-of-applicability-iso27701.md')) if r[0].startswith('A.3.')]
        self.assertEqual(len(shared), 29)
        for row in shared:
            with self.subTest(control=row[0]):
                twin = security[row[5]]
                same = lambda t: t.lower().replace('end point', 'endpoint')
                self.assertEqual(same(row[1]), same(twin[1]))
                self.assertEqual([row[2], row[4], row[6]], [twin[2], twin[4], twin[5]])

    def test_scans_the_builder_does_not_run_are_not_claimed(self):
        rows = {r[0]: r for r in control_rows(self.read('statement-of-applicability-iso27001.md'))}
        workflow = (ROOT / '.github/workflows/validate.yml').read_text(encoding='utf-8')
        if not re.search(r'gitleaks|osv-scanner|semgrep', workflow, re.I):
            self.assertEqual([rows['8.8'][4], rows['8.28'][4]], ['Planned', 'Planned'])

    def test_every_iso_citation_names_a_real_control(self):
        places = [*FORMS.glob('*.md'), *(ROOT / '.governance').rglob('*.md'), *(ROOT / 'directives').glob('*.md'),
                  *(ROOT / 'orchestration').glob('*.md')]
        for path in places:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertEqual(bad_citations(path.read_text(encoding='utf-8')), [])

    def test_the_citation_check_catches_the_errors_it_replaced(self):
        for wrong in ['ISO 42001 A.16', 'ISO 42001 A.4.1', 'ISO 42001:2024 Clause 9.3', 'ISO 42001 A.8.2 (Deployment)',
                      'ISO 42001 A.5.6', 'ISO 27001 5.12 (Data Governance)']:
            with self.subTest(citation=wrong):
                self.assertNotEqual(bad_citations(wrong), [])
        self.assertEqual(bad_citations('ISO 42001 A.8.4 (Communication of incidents), Clause 10.2'), [])

    def test_crosswalk_records_exist(self):
        text = self.read('standards-crosswalk-matrix.md')
        table = text[text.index('## ISO 9001 Records'):text.index('### Customer Requirements')]
        clauses = []
        for line in table.splitlines():
            cells = [c.strip() for c in line.strip('|').split('|')]
            if len(cells) == 3 and re.match(r'\d', cells[1]):
                clauses.append(cells[1].split()[0])
                for cited in re.findall(r'`[^`]+`(?: § [^;|]+)?', cells[2]):
                    self.assertEqual(bad_records(re.sub(r' for security controls$', '', cited.strip())), [])
        self.assertEqual(clauses, ['8.2', '8.3', '8.4', '8.5.1', '8.5.2', '8.5.3', '8.5.4', '8.5.5', '8.5.6', '8.6', '8.7'])

    def test_data_inventory_marks_customer_property(self):
        text = self.read('data-governance-documentation.md')
        section = text[text.index('## 1. Data Inventory'):text.index('## 2.')]
        rows = [[c.strip() for c in line.strip('|').split('|')] for line in section.splitlines() if line.startswith('|')]
        self.assertEqual(rows[0][6:9], ['Owner', 'Customer-Owned', 'Reason'])
        self.assertEqual({len(r) for r in rows}, {len(rows[0])})
        for rule in ['customer supplied the item', 'contract says it is theirs', 'write Yes until the customer confirms', 'Gate 2 checks']:
            self.assertIn(rule, section)
        self.assertIn('customer-owned', self.read('incident-response-plan.md'))
        self.assertIn('P2-AC-7', self.read('phase-gate-review.md'))

    def test_index_lists_every_form_and_counts_them(self):
        index = self.read('TEMPLATE-INDEX.md')
        inventory = index[index.index('## Template Inventory'):index.index('## CSRMC Element Coverage')]
        forms = sorted(p.name for p in FORMS.glob('*.md') if p.name != 'TEMPLATE-INDEX.md')
        self.assertEqual(sorted(re.findall(r'^\|[^|]+\| `([^`]+)` \|', inventory, re.M)), forms)
        for standard, pattern in {'ISO/IEC 42001': r'ISO(?:/IEC)? 42001', 'ISO/IEC 27001': r'ISO(?:/IEC)? 27001',
                                  'ISO/IEC 27701': r'ISO(?:/IEC)? 27701', 'ISO 9001': 'ISO 9001'}.items():
            count = sum(bool(re.search(pattern, self.read(f))) for f in forms)
            self.assertIn(f'| {standard} | {count} of {len(forms)} forms |', index)

    def test_the_auditor_files_the_statement_where_the_gate_looks(self):
        auditor = tomllib.loads((ROOT / 'subagents/dod-regulated/iso42001-auditor.toml').read_text(encoding='utf-8'))
        contract = auditor['output_contract']
        filed = [contract['output_base'] + d for d in contract['documents']]
        place = '.governance/Cross_Cutting/SoA/statement-of-applicability.md'
        self.assertIn(place, filed)
        for reader in ['.governance/security-compliance/evidence-traceability.md',
                       '.governance/Phase_Gates/Gate1_BusinessUnderstanding/governance-scope-statement.md']:
            self.assertIn(place, (ROOT / reader).read_text(encoding='utf-8'))

    def test_security_officer_review_is_required_not_optional(self):
        for name in ['.governance/security-compliance/evidence-traceability.md',
                     '.governance/Phase_Gates/Gate1_BusinessUnderstanding/governance-scope-statement.md']:
            lines = [l for l in (ROOT / name).read_text(encoding='utf-8').splitlines()
                     if l.startswith('| Security & Compliance Officer')]
            self.assertTrue(lines, name)
            for line in lines:
                self.assertIn('required', line)
                self.assertNotRegex(line, r'if regulated|N/A')

    def test_a_new_project_gets_the_corrected_forms(self):
        """A project manager creating a project today must not get the old lists."""
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run([sys.executable, 'automation/init_project.py', 'iso-check', d], cwd=ROOT,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            project = pathlib.Path(d) / 'iso-check'
            for name in [*SOA, 'ai-impact-assessment.md', 'ai-system-user-guide.md']:
                copy = (project / 'directives/templates' / name).read_text(encoding='utf-8')
                self.assertEqual(copy, self.read(name))
                for row in control_rows(copy):
                    self.assertEqual(bad_records(row[-1], project), [], row[0])


if __name__ == '__main__':
    unittest.main()

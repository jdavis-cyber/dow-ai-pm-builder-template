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
SECTIONS_42001 = {
    'A.2': 'Policies related to AI',
    'A.3': 'Internal organization',
    'A.4': 'Resources for AI systems',
    'A.5': 'Assessing impacts of AI systems',
    'A.6': 'AI system life cycle',
    'A.7': 'Data for AI systems',
    'A.8': 'Information for interested parties of AI systems',
    'A.9': 'Use of AI systems',
    'A.10': 'Third-party and customer relationships',
    'A.6.1': 'Management guidance for AI system development',
    'A.6.2': 'AI system life cycle',
}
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
    """(number, title, met by, applicable, why, state, ..., record) for each control line."""
    rows = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        if re.fullmatch(r'(?:A\.)?\d+(?:\.\d+)+', cells[0]) and len(cells) >= 7:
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


# Clause numbers and titles. 42001, 27001 and 27701 share one layout; {} is each standard's own subject.
SHARED_CLAUSES = {
    '4': 'Context of the organization', '4.1': 'Understanding the organization and its context',
    '4.2': 'Understanding the needs and expectations of interested parties',
    '4.3': 'Determining the scope of the {} management system',
    '4.4': '{} management system', '5': 'Leadership', '5.1': 'Leadership and commitment', '5.2': '{} policy',
    '5.3': 'Roles, responsibilities and authorities', '6': 'Planning', '6.1': 'Actions to address risks and opportunities',
    '6.1.1': 'General', '6.1.2': '{} risk assessment', '6.1.3': '{} risk treatment', '6.2': '{} objectives and planning to achieve them',
    '6.3': 'Planning of changes', '7': 'Support', '7.1': 'Resources', '7.2': 'Competence', '7.3': 'Awareness',
    '7.4': 'Communication', '7.5': 'Documented information', '7.5.1': 'General',
    '7.5.2': 'Creating and updating documented information', '7.5.3': 'Control of documented information', '8': 'Operation',
    '8.1': 'Operational planning and control', '8.2': '{} risk assessment', '8.3': '{} risk treatment',
    '9': 'Performance evaluation', '9.1': 'Monitoring, measurement, analysis and evaluation', '9.2': 'Internal audit',
    '9.2.1': 'General', '9.2.2': 'Internal audit programme', '9.3': 'Management review', '9.3.1': 'General',
    '9.3.2': 'Management review inputs', '9.3.3': 'Management review results', '10': 'Improvement',
    '10.1': 'Continual improvement', '10.2': 'Nonconformity and corrective action'}
CLAUSES = {std: {n: t.format(subject) for n, t in SHARED_CLAUSES.items()}
           for std, subject in {'42001': 'AI', '27001': 'Information security', '27701': 'Privacy'}.items()}
CLAUSES['42001'] |= {'6.1.4': 'AI system impact assessment', '8.4': 'AI system impact assessment'}
CLAUSES['27701'] |= {'4.3': 'Determining the scope of the privacy information management system',
                     '4.4': 'Privacy information management system'}
CLAUSES['9001'] = {'8': 'Operation', '8.1': 'Operational planning and control',
                   '8.2': 'Requirements for products and services', '8.3': 'Design and development of products and services',
                   '8.4': 'Control of externally provided processes, products and services', '8.5': 'Production and service provision',
                   '8.5.1': 'Control of production and service provision', '8.5.2': 'Identification and traceability',
                   '8.5.3': 'Property belonging to customers or external providers', '8.5.4': 'Preservation',
                   '8.5.5': 'Post-delivery activities', '8.5.6': 'Control of changes', '8.6': 'Release of products and services',
                   '8.7': 'Control of nonconforming outputs'}
CONTROLS = {'42001': {**SECTIONS_42001, **ISO_42001}, '27001': ISO_27001,
            '27701': {'A.1': 'PII controllers', 'A.2': 'PII processors', 'A.3': 'PII controllers and PII processors', **ISO_27701},
            '9001': {}}
YEARS = {'42001': '2023', '27001': '2022', '27701': '2025', '9001': '2026'}
CITED = re.compile(r'\s*(?:(?:,|/|;|&|and|to|through|-)\s*)*(?:\(|\*\*|Annex\s+(?=A\.)|Annex A[\s.]+|[Cc]ontrols?\s+)*(?P<clause>[Cc]lauses?\s+)?'
                   r'(?P<number>A\.\d+(?:\.\d+)*|\d+(?:\.\d+)+|(?<=lause )\d+|(?<=lauses )\d+|(?<=\d-)\d+)(?![\w%])'
                   r'(?:\*\*)?(?:\s*\((?P<title>[^)]*)\))?\)?')


def citations(text):
    """(standard, 'clause' or 'control', number, title or None) for each ISO citation, following lists like "A.4.3, A.7.2"."""
    for line in text.splitlines():
        for name in re.finditer(r'(?<![\w.])(42001|27001|27701|9001)(?::(\d{4}))?(?![\w-])', line):
            standard, year = name.groups()
            if year:
                yield standard, 'year', year, None
            at, clause = name.end(), False
            while cited := CITED.match(line, at):
                number = cited['number']
                clause = bool(cited['clause']) or (clause and not number.startswith('A.'))
                many = (cited['clause'] or '').lower() == 'clauses ' or line[cited.start('number') - 1] == '-'
                # In 42001 and 9001 a bare number is a clause. In 27001 it is a control.
                kind = 'clause' if clause or (standard != '27001' and not number.startswith('A.')) else 'control'
                yield standard, kind, number, None if many else cited['title']
                at = cited.end()


def bad_citations(text):
    """ISO citations in ``text`` with a number the standard does not have, or the wrong title or year."""
    bad = []
    for standard, kind, number, title in citations(text):
        if kind == 'year':
            if number != YEARS[standard]:
                bad.append(f'ISO {standard}:{number}')
            continue
        known = (CLAUSES if kind == 'clause' else CONTROLS)[standard]
        if number not in known:
            bad.append(f'ISO {standard} has no {kind} {number}')
        elif title and not known[number].lower().startswith(title.lower()):
            bad.append(f'ISO {standard} {number} is "{known[number]}", not "{title}"')
    # A control number further along a line that names only ISO 42001 is still a citation of it.
    for line in text.splitlines():
        if set(re.findall(r'42001|27001|27701|(?<!\d)9001', line)) == {'42001'}:
            bad += [f'ISO 42001 has no control {n}' for n in re.findall(r'(?<![\w.])A\.\d+(?:\.\d+)*', line)
                    if n not in CONTROLS['42001']]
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
                    self.assertEqual(row[3:5], ['Yes', 'Baseline'])  # the standards ask why each control is included
                    if row[2] == 'Builder':
                        self.assertIn(row[5], STATES)
                    else:
                        self.assertEqual(row[5], '[In place / Partly in place / Planned]')
                    self.assertEqual(bad_records(row[-1]), [])
                    if 'No form yet' in row[-1]:
                        self.assertNotEqual(row[5], 'In place')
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
                twin = security[row[6]]
                same = lambda t: t.lower().replace('end point', 'endpoint')
                self.assertEqual(same(row[1]), same(twin[1]))
                self.assertEqual([row[2], row[5], row[7]], [twin[2], twin[5], twin[6]])

    def test_the_builder_claims_only_what_it_does(self):
        rows = {r[0]: r for r in control_rows(self.read('statement-of-applicability-iso27001.md'))}
        self.assertEqual({k: rows[k][5] for k in ['8.8', '8.28']}, {'8.8': 'Planned', '8.28': 'Planned'})
        for control in ['5.3', '8.4', '8.9', '8.25', '8.29']:
            self.assertEqual(rows[control][5], 'Partly in place', control)
        events = {r[0]: r for r in control_rows(self.read('statement-of-applicability.md'))}['A.6.2.8']
        self.assertEqual(events[5], 'Partly in place')

    def test_every_iso_citation_names_a_real_control(self):
        listed = subprocess.run(['git', 'ls-files', '-z', '*.md', '*.toml', '*.json'], cwd=ROOT, capture_output=True, text=True,
                                encoding='utf-8', check=True).stdout.split('\0')
        places = [ROOT / p for p in listed if p and not p.startswith(('docs/verification/', 'subagents/global/voltagent/'))]
        self.assertGreater(len(places), 60)
        for path in places:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertEqual(bad_citations(path.read_text(encoding='utf-8')), [])

    def test_the_citation_check_catches_the_errors_it_replaced(self):
        for wrong in ['ISO 42001 A.16', 'ISO 42001 A.16 and ISO 27701 A.3.27', 'ISO 42001 A.4.1', 'ISO 42001:2024 Clause 9.3',
                      'ISO 42001 A.8.2 (Deployment)', 'ISO 42001 A.5.6', 'ISO 42001 A.5 (AI System Documentation)',
                      'ISO 42001 A.7 (Monitoring & Measurement)', 'ISO 42001 A.6.1 (Fairness & Bias Assessment)',
                      'ISO 42001 A.7.5, A.9.9', 'ISO 42001 deployment controls (A.13)', 'ISO 42001 Clause 12.9', 'ISO 42001 Clause 9.1 (Management review)',
                      'ISO 27001 5.12 (Data Governance)', 'ISO 27001 5.99', 'ISO 27001 A.12.4', 'ISO 27001:2022 5.12 (Wrong)',
                      'ISO 27001 5.24, 5.77', 'ISO 27701 A.9.9', 'ISO 27701:2019', 'ISO 9001 Clause 8.9',
                      'ISO 27001 control 5.99', 'ISO/IEC 27001:2022 Annex A.5.99', 'ISO 27001 Annex A 5.99', 'ISO 27701 (A.9.9)',
                      'ISO 27001 Control 5.99', 'ISO 27001 Annex A control 5.99', 'ISO 27001 (5.99)', 'ISO 27001 (5.24), 5.99', 'ISO 27701 (A.3.27), A.9.9', 'ISO 27001 **5.99**',
                      'ISO 42001 (Clause 12.9)', 'ISO 27701 Annex A (A.9.9)', 'ISO 42001 clause 12.9', 'ISO 9001 clause 8.99', 'ISO 42001 clauses 3-6']:
            with self.subTest(citation=wrong):
                self.assertNotEqual(bad_citations(wrong), [])
        for right in ['ISO 42001 A.8.4 (Communication of incidents), Clause 10.2', 'ISO 42001 A.4.3, A.7.2 to A.7.6',
                      'ISO 27001 5.24, 5.26', 'ISO 27001 Annex A 5.24', 'ISO 27701 (A.3.27)', 'ISO 27001 Clause 6.1.3', 'ISO/IEC 42001, 27001 and 27701',
                      'ISO 42001 Clauses 4-6 (Context, Leadership, Planning)', 'ISO 42001 Clause 4.3/5.1', 'ISO 9001 Clause 8.5.3']:
            with self.subTest(citation=right):
                self.assertEqual(bad_citations(right), [])

    def test_crosswalk_rows_name_real_controls(self):
        text = self.read('standards-crosswalk-matrix.md')
        table = text[text.index('## Crosswalk Rows'):text.index('## ISO 9001 Records')]
        rows = [[c.strip() for c in line.strip('|').split('|')] for line in table.splitlines() if line.startswith('|')]
        self.assertEqual([rows[0][2], rows[0][4], rows[0][5]], ['ISO/IEC 42001', 'ISO/IEC 27001', 'ISO/IEC 27701'])
        for row in rows[2:]:
            for cell, standard in ((2, '42001'), (4, '27001'), (5, '27701')):
                with self.subTest(topic=row[0], standard=standard):
                    self.assertEqual(bad_citations(f'ISO {standard} {row[cell]}'), [])

    def test_gate_1_has_a_task_that_drafts_its_forms(self):
        """Gate 1 asks for these forms, so the board must give someone the job of filling them in."""
        for board in ['orchestration/tasks.md', 'orchestration/task-board-template.md']:
            text = (ROOT / board).read_text(encoding='utf-8')
            task = text[text.index('#### TASK-011'):text.index('#### TASK-012')]
            self.assertIn('**Owner Agent**: Program Analyst', task)  # the officer who reviews the forms must not write them
            for form in [*SOA, 'ai-impact-assessment.md', 'risk-register.md']:
                self.assertIn(f'directives/templates/{form}', task)
                self.assertIn(f'`docs/product/{form}`', task)

    def test_cited_sections_cover_what_they_are_cited_for(self):
        """A heading can exist while its section says nothing about the control that points to it."""
        needed = {
            ('data-governance-documentation.md', '7.2 Disposal Procedures'): ['Temporary Files', 'Return or Transfer'],
            ('data-governance-documentation.md', '1. Data Inventory'): ['Labels:', 'Name the provider in Reason'],
            ('operational-monitoring-plan.md', '4.4 Operational Metrics'): ['**Capacity**'],
            ('governance-scope-statement.md', '4.2 Governance Roles & Project Team'): ['Outside developer or subcontractor'],
            ('../../orchestration/system-spec-template.md', 'Technology Stack'): ['**Environments**'],
            ('statement-of-applicability.md', '3. Control Applicability Matrix - ISO/IEC 42001:2023 Annex A'): ['**Why it applies**'],
            ('statement-of-applicability-iso27001.md', '2. Controls'): ['**Why it applies**', 'not fully in place'],
            ('statement-of-applicability-iso27701.md', '2. Role'): ['**Why it applies**', 'overrides the Yes'],
        }
        for (form, heading), lines in needed.items():
            section = re.search(rf'^(#+) {re.escape(heading)}$(.*?)(?=^#+ |\Z)', self.read(form), re.M | re.S)
            self.assertIsNotNone(section, f'{form}: {heading}')
            for line in lines:
                with self.subTest(form=form, needs=line):
                    self.assertIn(line, section[2])

    def test_the_gate_review_has_a_line_for_the_security_officer(self):
        self.assertRegex(self.read('phase-gate-review.md'),
                         r'(?m)^\| \[Name\] \| Security & Compliance Officer \(required at every gate\) \|')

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

    def test_the_auditor_checks_the_statement_and_does_not_write_it(self):
        """The auditor works for the officer who signs the statement, so the draft must come from someone else."""
        auditor = tomllib.loads((ROOT / 'subagents/dod-regulated/iso42001-auditor.toml').read_text(encoding='utf-8'))
        contract = auditor['output_contract']
        filed = [contract['output_base'] + d for d in contract['documents']]
        place = '.governance/Cross_Cutting/SoA/statement-of-applicability.md'
        self.assertNotIn(place, filed)
        self.assertTrue(all('/Audit_Records/iso42001/' in f for f in filed), filed)
        for reader in ['.governance/security-compliance/evidence-traceability.md',
                       '.governance/Phase_Gates/Gate1_BusinessUnderstanding/governance-scope-statement.md']:
            self.assertIn(place, (ROOT / reader).read_text(encoding='utf-8'))
        guide = (ROOT / 'orchestration/OPERATING.md').read_text(encoding='utf-8')
        for folder in ['.governance/Cross_Cutting/SoA/', '.governance/Cross_Cutting/Risk_Register/',
                       '.governance/security-compliance/ISO42001_Annex_A/A.5_Impact_Assessment/',
                       '.governance/Phase_Gates/Gate1_BusinessUnderstanding/']:
            self.assertIn(f'| `{folder}` |', guide)
        self.assertIn('| `governance-scope-statement.md` | Stays in `docs/product/`', guide)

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

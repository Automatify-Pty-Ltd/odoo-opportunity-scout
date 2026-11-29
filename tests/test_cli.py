"""End-to-end checks for saved audits; synthetic data, no network."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from _audit_common import calculate, check_config, rating, read_json, render, write_json


def sample_patch():
    source = {'id': 'S1', 'title': 'Synthetic process demonstration', 'url': '', 'method': 'provided', 'status': 'read', 'accessed': '2026-11-29', 'published': None, 'note': 'Test input, not a real company.', 'evidence_files': ['evidence/process.txt'], 'failure': None, 'user_feedback': None}
    finding = {'id': 'G1', 'status': 'observed', 'summary': 'A synthetic customer must enter the same details twice.', 'effect': 'Repeated entry in the tested process.', 'limitations': 'Synthetic demonstration only.', 'severity': 'medium', 'source_ids': ['S1']}
    opportunity = {'id': 'O1', 'question_ids': ['Q04'], 'confidence_finding_id': 'G1', 'affected_area': 'Customer registration forms', 'benefit_example': '', 'summary': 'Reuse customer details', 'root_cause': 'duplicate-form-records', 'task': 'Customer completes two forms.', 'current_steps': 'First form, then a second form.', 'works': 'Both forms accept input.', 'finding_ids': ['G1'], 'hypothesis_ids': [], 'source_ids': ['S1'], 'benefit_score': 6, 'benefit_reason': 'Recurring repeated work in the synthetic scenario.', 'confidence': 'medium', 'confidence_reason': 'The task is demonstrated; volume is an assumption.', 'alternatives': ['Separate forms may serve different purposes.'], 'next_check': 'Confirm frequency and whether details can be reused.'}
    rec = {'id': 'R1', 'title': 'Reuse the saved details', 'why': 'Addresses G1 by removing repeated entry.', 'opportunity_id': 'O1', 'finding_ids': ['G1'], 'hypothesis_ids': [], 'source_ids': ['S1'], 'benefit_score': 6, 'confidence': 'medium', 'estimates': {'effort_hours': 2, 'setup_cost': 0, 'elapsed_days': 1}, 'estimate_basis': 'Illustrative test estimates, not a quote.', 'resources': ['Existing form administrator'], 'dependencies': [], 'options': ['Check current form settings first.'], 'success_measure': 'Customers enter the details once.'}
    return {'questions': [{'id': 'Q04', 'perspective': 'Repeated entry', 'task': 'Complete the two forms', 'reason': 'A supplied demonstration indicates repeated work.', 'result': 'Repeated entry was demonstrated; volume remains unknown.'}], 'sources': [source], 'findings': [finding], 'opportunities': [opportunity], 'recommendations': [rec], 'website': [{'id': 'W1', 'result': 'limited', 'tasks': ['Understand form instructions'], 'source_ids': ['S1'], 'finding_ids': ['G1'], 'note': 'Instructions do not explain why details repeat.'}], 'narrative': {'scope_reason': 'Only the supplied synthetic process is being tested.', 'business_context': 'Synthetic wholesale company serving retailers.', 'main_reason': 'A demonstrated repeated task supports a possible improvement.', 'deferred': ['Internal data transfer not tested.'], 'follow_up': []}}


class AuditCLI(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.cwd = Path(self.temp.name)
        self.run_dir = None

    def tearDown(self):
        self.temp.cleanup()

    def command(self, script, *args, success=True):
        result = subprocess.run([sys.executable, str(ROOT / 'scripts' / script), *map(str, args)], cwd=self.cwd, text=True, capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        return json.loads(result.stderr)['error']

    def init(self, *args):
        result = self.command('init_audit.py', 'example.com', '--date', '2026-11-29', '--outcome', 'Find supported improvements', *args)
        self.run_dir = Path(result['run'])
        return result

    def update(self, patch, success=True):
        file = self.cwd / 'patch.json'
        write_json(file, patch)
        return self.command('update_audit.py', self.run_dir, '--input', file, success=success)

    def populated(self):
        self.init()
        (self.run_dir / 'evidence/process.txt').write_text('Synthetic observation of two forms.', encoding='utf-8')
        self.update(sample_patch())
        return read_json(self.run_dir / 'audit.json')

    def test_complete_unknown_and_existing_odoo_workflows(self):
        self.populated()
        result = self.command('calculate_audit.py', self.run_dir)
        self.assertEqual(result['opportunity_score'], 6)
        self.assertEqual(result['website_score'], 5)
        self.assertEqual(result['website_coverage'], {'assessed': 1, 'applicable': 5, 'provisional': True})
        self.assertEqual(result['recommendations'][0]['priority'], 2)
        self.command('render_report.py', self.run_dir)
        self.command('validate_audit.py', self.run_dir, '--stage', 'final')
        report = (self.run_dir / 'report.md').read_text()
        self.assertIn('6.0/10', report)
        self.assertIn('AUD setup', report)
        self.assertNotIn('{{', report)
        self.assertNotIn('<!--', report)
        self.update({'odoo': {'status': 'uses_odoo', 'source_ids': ['S1'], 'note': 'Synthetic current Odoo demonstration.'}})
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        self.command('validate_audit.py', self.run_dir, '--stage', 'final')

    def test_overrides_snapshot_and_repeated_runs(self):
        overrides = self.cwd / 'overrides.json'
        write_json(overrides, {'headline_opportunity_count': 2, 'audit_depths': {'focused': {'max_sources': 7}}})
        first = self.init('--currency', 'NZD', '--overrides', overrides)
        self.assertEqual(first['currency'], 'NZD')
        self.assertEqual(first['source_allowance'], 7)
        before = (self.run_dir / 'audit.json').read_bytes()
        old_run = self.run_dir
        second = self.init()
        self.assertNotEqual(first['run'], second['run'])
        self.assertEqual((old_run / 'audit.json').read_bytes(), before)
        self.assertEqual(read_json(old_run / 'audit.json')['config']['headline_opportunity_count'], 2)

    def test_template_changes_and_literal_evidence(self):
        data = self.populated()
        data['derived'] = calculate(data)
        data['narrative']['main_reason'] = 'The page literally displays {{DATE}}.'
        template = (ROOT / 'assets/report-template.md').read_text()
        from unittest.mock import patch
        with patch.object(Path, 'read_text', return_value=template.replace('## 8. Sources', '## 8. Evidence register')):
            report = render(data, self.run_dir)
            self.assertIn('## 8. Evidence register', report)
            self.assertIn('literally displays {{DATE}}', report)
        for broken in (template + '\n{{UNFILLED_1}}', template.replace('{{SECTION_8}}', '')):
            with patch.object(Path, 'read_text', return_value=broken):
                with self.assertRaisesRegex(ValueError, 'template'):
                    render(data, self.run_dir)

    def test_report_explains_itself_and_opportunity_perspectives(self):
        data = self.populated()
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        report = (self.run_dir / 'report.md').read_text()
        self.assertLess(report.index('## What this report is'), report.index('## Opportunity Score'))
        self.assertIn('- **Confidence in this assessment:** Medium.', report)
        self.assertIn('- **What was examined:** Repeated entry', report)
        self.assertIn('**Perspectives used:** Repeated entry', report)
        self.assertIn('**What was found:** A synthetic customer', report)
        self.assertIn('**Where the change belongs:** Customer registration forms', report)
        self.update({'opportunities': [{'id': 'O1', 'affected_area': ''}]})
        self.command('calculate_audit.py', self.run_dir)
        self.assertIn('affected_area', self.command('render_report.py', self.run_dir, success=False))
        self.update({'opportunities': [{'id': 'O1', 'affected_area': 'Customer registration forms'}]})
        self.assertNotIn('focused (user selected)', report)
        self.update({'opportunities': [{'id': 'O1', 'question_ids': []}]})
        self.command('calculate_audit.py', self.run_dir)
        self.assertIn('question_ids', self.command('render_report.py', self.run_dir, success=False))

    def test_report_describes_inputs_and_uncalculated_actions_honestly(self):
        data = self.populated()
        for website in data['website']:
            website.update(result='unknown', tasks=[], source_ids=[], finding_ids=[], note='Not assessed from supplied records.')
        data['recommendations'][0]['benefit_score'] = None
        data['recommendations'][0]['estimates'] = {'effort_hours': None, 'setup_cost': None, 'elapsed_days': None}
        write_json(self.run_dir / 'audit.json', data)
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        report = (self.run_dir / 'report.md').read_text()
        self.assertIn('This report examines information supplied for the review', report)
        self.assertNotIn("This report checks a company's website", report)
        self.assertIn('No numerical priority was calculated', report)
        self.assertNotIn('The order balances likely benefit', report)
        self.assertIn('No website task was assessed', report)
        self.assertNotIn('Readability and access (W4)', report)
        self.assertNotIn('1 scored improvements', report)

    def test_confidence_uses_chosen_issue_not_first_context_record(self):
        data = self.populated()
        context = dict(data['findings'][0], id='G2', summary='A background record lists customer name and address.')
        data['findings'].insert(0, context)
        data['opportunities'][0]['finding_ids'] = ['G2', 'G1']
        data['opportunities'][0]['confidence_finding_id'] = 'G1'
        write_json(self.run_dir / 'audit.json', data)
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        header = (self.run_dir / 'report.md').read_text().split('## 1.')[0]
        self.assertIn('A synthetic customer must enter the same details twice', header)
        self.assertNotIn(context['summary'], header)
        self.assertIn('Synthetic process demonstration', header)
        self.assertIn('- **Information used:** 1 supplied record:', header)
        self.update({'opportunities': [{'id': 'O1', 'confidence_finding_id': None}]})
        self.command('calculate_audit.py', self.run_dir)
        self.assertIn('confidence_finding_id', self.command('render_report.py', self.run_dir, success=False))

    def test_below_minimum_needs_scope_reason(self):
        data = self.populated()
        data['narrative']['scope_reason'] = ''
        write_json(self.run_dir / 'audit.json', data)
        self.command('calculate_audit.py', self.run_dir)
        self.assertIn('questions_min', self.command('render_report.py', self.run_dir, success=False))
        self.update({'narrative': {'scope_reason': 'Evidence is sufficient for this narrowly requested task.'}})
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        self.command('validate_audit.py', self.run_dir, '--stage', 'final')

    def test_replace_question_preserves_history_and_allowance(self):
        self.init('--depth', 'quick')
        questions = [dict(sample_patch()['questions'][0], id=name) for name in ('Q01', 'Q02')]
        self.update({'questions': questions})
        self.assertIn('maximum', self.update({'questions': [dict(questions[0], id='Q03')]}, success=False))
        result = self.update({'defer_questions': [{'id': 'Q01', 'reason': 'New evidence makes another task more useful.'}], 'questions': [dict(questions[0], id='Q03')]})
        data = read_json(self.run_dir / 'audit.json')
        self.assertEqual([q['id'] for q in data['questions']], ['Q02', 'Q03'])
        self.assertIn('Q01', data['narrative']['deferred'][0])
        self.assertEqual(result['sources_remaining'], 5)
        self.update({'narrative': {'deferred': ['A clearer explanation of unexamined work.']}})
        deferred = read_json(self.run_dir / 'audit.json')['narrative']['deferred']
        self.assertTrue(any(line.startswith('Q01:') for line in deferred))
        self.assertIn('A clearer explanation of unexamined work.', deferred)

    def test_record_scaffold_and_planned_source(self):
        scaffold = self.command('update_audit.py', '--template', 'opportunities')
        self.assertIsNone(scaffold['opportunities'][0]['benefit_score'])
        self.assertEqual(scaffold['opportunities'][0]['confidence'], 'low')
        self.init()
        source = dict(sample_patch()['sources'][0], status='planned', evidence_files=[])
        self.update({'sources': [source]})
        self.update({'sources': [{'id': 'S1', 'status': 'read'}]})
        self.assertEqual(len(read_json(self.run_dir / 'audit.json')['sources']), 1)
        self.assertIn('immutable', self.update({'sources': [{'id': 'S1', 'note': 'rewrite'}]}, success=False))

    def test_compact_pattern_index_and_report_links(self):
        patterns = self.command('verify_skill.py', '--patterns')['patterns']
        self.assertEqual(len(patterns), 32)
        self.assertEqual(len({p['id'] for p in patterns}), 32)
        self.populated()
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        report = (self.run_dir / 'report.md').read_text()
        import re
        anchors = set(re.findall(r'<a id="([^"]+)"', report))
        fragments = set(re.findall(r'\]\(#([^)]+)\)', report))
        self.assertTrue(fragments <= anchors, fragments - anchors)
        self.assertIn('prerequisites: None', report)
        self.assertEqual(len(re.findall(r'<a id="([^"]+)"', report)), len(anchors))
        self.assertIn('10 × 1 earned points / 2 available points', report)

    def test_boundaries(self):
        config = read_json(ROOT / 'config.json')
        check_config(config)
        for key, examples in {'effort_hours_max': [(0,1),(2,1),(2.1,2),(8,2),(24,3),(80,4),(81,5)], 'setup_cost_max': [(0,1),(0.1,2),(500,2),(501,3),(2500,3),(10000,4),(10001,5)], 'elapsed_days_max': [(1,1),(7,2),(30,3),(90,4),(91,5)]}.items():
            for value, expected in examples:
                self.assertEqual(rating(value, config['implementation_ratings'][key]), expected)
            self.assertIsNone(rating(None, config['implementation_ratings'][key]))
        config['implementation_ratings']['setup_cost_max'][1] = -1
        with self.assertRaises(ValueError):
            check_config(config)

    def test_top_scores_confidence_unknowns_and_dependencies(self):
        data = self.populated()
        data['opportunities'] = [dict(data['opportunities'][0], id=f'O{i}', root_cause=f'cause-{i}', benefit_score=v, confidence=c) for i, (v,c) in enumerate([(8,'high'),(7,'medium'),(6,'high'),(3,'high')],1)]
        write_json(self.run_dir / 'audit.json', data)
        result = self.command('calculate_audit.py', self.run_dir)
        self.assertEqual(result['opportunity_score'], 7)
        self.assertEqual(result['headline_confidence'], 'medium')
        rec = copy.deepcopy(data['recommendations'][0])
        rec.update(id='R2', title='Prerequisite', dependencies=[], benefit_score=None)
        rec['estimates'] = {'effort_hours': None, 'setup_cost': None, 'elapsed_days': None}
        data['recommendations'][0]['dependencies'] = ['R2']
        data['recommendations'].append(rec)
        write_json(self.run_dir / 'audit.json', data)
        result = self.command('calculate_audit.py', self.run_dir)
        self.assertEqual([r['id'] for r in result['recommendations']], ['R2','R1'])
        self.assertIsNone(result['recommendations'][0]['priority'])
        data['recommendations'][1]['dependencies'] = ['R1']
        write_json(self.run_dir / 'audit.json', data)
        self.assertIn('cycle', self.command('calculate_audit.py', self.run_dir, success=False))

    def test_corrupt_inputs_and_reports_are_rejected(self):
        data = self.populated()
        original = copy.deepcopy(data)
        mutations = [
            lambda d: d['findings'][0].update(source_ids=['S99']),
            lambda d: d['sources'][0].update(evidence_files=['../outside.txt']),
            lambda d: d['opportunities'][0].update(confidence='low'),
            lambda d: d['opportunities'].append(dict(d['opportunities'][0], id='O2')),
        ]
        for mutate in mutations:
            data = copy.deepcopy(original)
            mutate(data)
            write_json(self.run_dir / 'audit.json', data)
            self.command('validate_audit.py', self.run_dir, success=False)
        write_json(self.run_dir / 'audit.json', original)
        self.command('calculate_audit.py', self.run_dir)
        self.command('render_report.py', self.run_dir)
        with (self.run_dir / 'report.md').open('a') as stream:
            stream.write('\nInvented result.\n')
        self.assertIn('differs', self.command('validate_audit.py', self.run_dir, '--stage', 'final', success=False))
        data = read_json(self.run_dir / 'audit.json')
        data['derived']['opportunity_score'] = 10
        write_json(self.run_dir / 'audit.json', data)
        self.assertIn('stale', self.command('calculate_audit.py', self.run_dir, '--check', success=False))

    def test_failure_pauses_and_requires_feedback(self):
        self.init()
        failed = sample_patch()['sources'][0]
        failed.update(status='unread', failure='blocked', evidence_files=[], note='Synthetic bot wall.')
        result = self.update({'sources': [failed]})
        self.assertEqual(result['status'], 'paused')
        self.assertIn('Paused', self.command('calculate_audit.py', self.run_dir, success=False))
        self.assertIn('Paused', self.update({'narrative': {'main_reason': 'Continue anyway'}}, success=False))
        result = self.update({'user_feedback': {'S1': 'User explicitly requested skipping this blocked source.'}})
        self.assertEqual(result['status'], 'in_progress')
        self.command('calculate_audit.py', self.run_dir)

    def test_unknown_estimate_and_evidence_symlink(self):
        data = self.populated()
        data['recommendations'][0]['estimates']['setup_cost'] = None
        write_json(self.run_dir / 'audit.json', data)
        result = self.command('calculate_audit.py', self.run_dir)
        self.assertIsNone(result['recommendations'][0]['priority'])
        self.command('render_report.py', self.run_dir)
        report = (self.run_dir / 'report.md').read_text()
        self.assertNotIn('cost None', report)
        outside = self.cwd / 'outside.txt'
        outside.write_text('Outside evidence directory.')
        (self.run_dir / 'evidence/outside.txt').symlink_to(outside)
        data['sources'][0]['evidence_files'] = ['evidence/outside.txt']
        write_json(self.run_dir / 'audit.json', data)
        self.assertIn('inside evidence', self.command('validate_audit.py', self.run_dir, success=False))

    def test_source_ceiling_and_unknown_scores(self):
        self.init('--depth', 'quick')
        sources = [dict(sample_patch()['sources'][0], id=f'S{i}', evidence_files=[]) for i in range(1,7)]
        self.assertIn('allowance', self.update({'sources': sources}, success=False))
        self.assertEqual(read_json(self.run_dir / 'audit.json')['sources'], [])
        self.command('calculate_audit.py', self.run_dir)
        data = read_json(self.run_dir / 'audit.json')['derived']
        self.assertIsNone(data['opportunity_score'])
        self.assertIsNone(data['website_score'])
        self.assertIsNone(data['headline_confidence'])


if __name__ == '__main__':
    unittest.main()

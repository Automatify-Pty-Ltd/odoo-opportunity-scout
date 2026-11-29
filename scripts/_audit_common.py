"""Shared audit data operations. No web access or business judgments."""
import argparse
import copy
from datetime import date
import html
import json
import math
from pathlib import Path
import re
import tempfile
import os
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
COLLECTIONS = ('questions', 'sources', 'findings', 'hypotheses', 'opportunities', 'website', 'recommendations')


def read_json(path):
    def reject(value):
        raise ValueError(f'Non-finite JSON number: {value}')
    return json.loads(Path(path).read_text(encoding='utf-8'), parse_constant=reject)


def write_json(path, data):
    path = Path(path)
    # ponytail: same-directory replacement protects a single writer from partial writes.
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as stream:
        pending = Path(stream.name)
        try:
            json.dump(data, stream, indent=2, ensure_ascii=False, allow_nan=False)
            stream.write('\n')
        except Exception:
            pending.unlink(missing_ok=True)
            raise
    try:
        os.replace(pending, path)
    finally:
        pending.unlink(missing_ok=True)


def merge(base, changes):
    result = copy.deepcopy(base)
    for key, value in changes.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def check_config(config):
    keys = {'config_version', 'currency', 'default_audit_depth', 'audit_depths', 'headline_opportunity_count', 'implementation_ratings'}
    if not isinstance(config, dict) or set(config) != keys or type(config['config_version']) is not int or config['config_version'] != 1:
        raise ValueError('Config must use version 1 and the documented keys')
    if not isinstance(config['currency'], str) or not re.fullmatch('[A-Z]{3}', config['currency']):
        raise ValueError('currency must be a three-letter uppercase code, such as AUD')
    if type(config['headline_opportunity_count']) is not int or config['headline_opportunity_count'] < 1:
        raise ValueError('headline_opportunity_count must be a positive integer')
    if not isinstance(config['audit_depths'], dict) or set(config['audit_depths']) != {'quick', 'focused', 'broader'} or config['default_audit_depth'] not in config['audit_depths']:
        raise ValueError('Config must define quick, focused, broader, and a valid default depth')
    for name, limits in config['audit_depths'].items():
        if not isinstance(limits, dict) or set(limits) != {'questions_min', 'questions_max', 'max_sources'} or not all(type(v) is int and v > 0 for v in limits.values()) or limits['questions_min'] > limits['questions_max']:
            raise ValueError(f'Invalid question/source limits for {name}')
    if not isinstance(config['implementation_ratings'], dict) or set(config['implementation_ratings']) != {'effort_hours_max', 'setup_cost_max', 'elapsed_days_max'}:
        raise ValueError('Missing or unknown implementation rating array')
    for name, limits in config['implementation_ratings'].items():
        if not isinstance(limits, list) or len(limits) != 5 or limits[-1] is not None or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in limits[:-1]) or not all(a < b for a, b in zip(limits[:-2], limits[1:-1])):
            raise ValueError(f'{name} needs four increasing nonnegative ceilings followed by null')
    return config


def load_run(run):
    run = Path(run).resolve()
    if (run / 'audit.json').resolve().parent != run:
        raise ValueError('audit.json must be inside the run directory')
    return run, read_json(run / 'audit.json')


def evidence_path(run, name):
    candidate = (run / name).resolve()
    if not (run / 'evidence').resolve().is_relative_to(run) or Path(name).is_absolute() or not candidate.is_relative_to((run / 'evidence').resolve()):
        raise ValueError(f'Evidence path must stay inside evidence/: {name}')
    if not candidate.is_file():
        raise ValueError(f'Evidence file not found: {name}')
    return candidate


def unresolved(data):
    return [s for s in data['sources'] if s['failure'] is not None and not s['user_feedback']]


def validate(data, run, final=False, calculated=False):
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError as exc:
        raise ValueError('Install dependencies: python3 -m pip install -r <skill>/requirements.txt') from exc
    schema = read_json(ROOT / 'assets/audit.schema.json')
    errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data), key=lambda e: str(list(e.path)))
    if errors:
        error = errors[0]
        raise ValueError(f'{".".join(map(str, error.path)) or "audit"}: {error.message}')
    check_config(data['config'])
    date.fromisoformat(data['subject']['date'])
    limits = data['config']['audit_depths'][data['depth']]
    if len(data['questions']) > limits['questions_max']:
        raise ValueError('Selected questions exceed the configured maximum')
    if len([s for s in data['sources'] if s['status'] != 'skipped']) > limits['max_sources']:
        raise ValueError('Source allowance exceeded; stop and report unfinished work')
    ids = {}
    for collection in COLLECTIONS:
        records = data[collection]
        values = [r['id'] for r in records]
        if len(values) != len(set(values)):
            raise ValueError(f'Duplicate IDs in {collection}')
        ids[collection] = {r['id']: r for r in records}
    known_questions = set(re.findall(r'^\| (Q\d+) \|', (ROOT / 'audit-pattern-questions.md').read_text(), re.M))
    if not set(ids['questions']) <= known_questions:
        raise ValueError('Unknown pattern question ID')
    references = {'source_ids': 'sources', 'finding_ids': 'findings', 'hypothesis_ids': 'hypotheses', 'dependencies': 'recommendations'}
    for collection in COLLECTIONS:
        for record in data[collection]:
            for field, target in references.items():
                if not set(record.get(field, [])) <= set(ids[target]):
                    raise ValueError(f'{record["id"]}: unknown {field}')
            for filename in record.get('evidence_files', []):
                evidence_path(run, filename)
    for source in data['sources']:
        if source['failure'] is not None and source['status'] not in ('unread', 'partial'):
            raise ValueError(f'{source["id"]}: failure must remain unread or partial')
    if not set(data['odoo']['source_ids']) <= set(ids['sources']):
        raise ValueError('Odoo status references an unknown source')
    usable = {s['id'] for s in data['sources'] if s['status'] in ('read', 'partial') and s['failure'] is None}
    if data['odoo']['status'] != 'unknown' and not usable.intersection(data['odoo']['source_ids']):
        raise ValueError('Confirmed Odoo use or non-use needs readable evidence')
    for finding in data['findings']:
        if finding['status'] != 'unknown' and not usable.intersection(finding['source_ids']):
            raise ValueError(f'{finding["id"]}: finding needs a readable supporting source')
    causes = set()
    for opportunity in data['opportunities']:
        if not set(opportunity.get('question_ids', [])) <= set(ids['questions']):
            raise ValueError(f'{opportunity["id"]}: question_ids must refer to selected questions')
        if final and any(not opportunity.get(field, '').strip() for field in ('affected_area', 'task', 'current_steps', 'benefit_reason')):
            raise ValueError(f'{opportunity["id"]}: explain affected_area, task, current_steps, and benefit_reason for a new reader')
        if final and not opportunity.get('question_ids'):
            raise ValueError(f'{opportunity["id"]}: link the opportunity to its investigation perspectives with question_ids')
        if opportunity.get('confidence_finding_id') is not None and opportunity['confidence_finding_id'] not in opportunity['finding_ids']:
            raise ValueError(f'{opportunity["id"]}: confidence_finding_id must identify its relevant finding')
        if final and opportunity['benefit_score'] is not None and not opportunity.get('confidence_finding_id'):
            raise ValueError(f'{opportunity["id"]}: select confidence_finding_id to explain the confidence basis')
        if opportunity['benefit_score'] is not None:
            if opportunity['confidence'] == 'low' or not opportunity['finding_ids'] or not opportunity['benefit_reason'].strip():
                raise ValueError(f'{opportunity["id"]}: scored benefit needs supported findings, a reason, and non-low confidence')
            if not all(ids['findings'][f]['status'] != 'unknown' for f in opportunity['finding_ids']):
                raise ValueError(f'{opportunity["id"]}: unknown findings cannot support a benefit score')
            cause = opportunity['root_cause'].strip().casefold()
            if not cause or cause in causes:
                raise ValueError('Scored opportunities must have distinct root_cause keys')
            causes.add(cause)
    if set(ids['website']) != {'W1', 'W2', 'W3', 'W4', 'W5'}:
        raise ValueError('Website checks must include W1–W5; leave unexamined areas unknown')
    for check in data['website']:
        if check['result'] in ('no_issue', 'limited', 'failed') and (not usable.intersection(check['source_ids']) or not check['tasks']):
            raise ValueError(f'{check["id"]}: assessed result needs readable evidence and tested tasks')
        if check['result'] in ('limited', 'failed') and not check['finding_ids']:
            raise ValueError(f'{check["id"]}: issue needs finding IDs')
    for rec in data['recommendations']:
        if not rec['finding_ids'] and not rec['hypothesis_ids']:
            raise ValueError(f'{rec["id"]}: recommendation must link to findings or hypotheses')
        if rec['opportunity_id'] is not None:
            parent = ids['opportunities'].get(rec['opportunity_id'])
            if parent is None:
                raise ValueError(f'{rec["id"]}: unknown opportunity_id')
            if rec['benefit_score'] is not None and (parent['benefit_score'] is None or rec['benefit_score'] > parent['benefit_score']):
                raise ValueError(f'{rec["id"]}: action benefit exceeds supported opportunity benefit')
        if rec['benefit_score'] is not None and (rec['confidence'] == 'low' or not rec['finding_ids']):
            raise ValueError(f'{rec["id"]}: unsupported action benefit')
        if any(v is not None for v in rec['estimates'].values()) and not rec['estimate_basis'].strip():
            raise ValueError(f'{rec["id"]}: estimates need a stated basis')
    if unresolved(data) and data['status'] != 'paused':
        raise ValueError('Web-tool failure requires paused status until user feedback')
    if final:
        if data['status'] == 'paused' or unresolved(data):
            raise ValueError('Audit is paused; wait for user feedback')
        if len(data['questions']) < limits['questions_min'] and not data['narrative'].get('scope_reason', '').strip():
            raise ValueError('Below configured questions_min: record narrative.scope_reason for early stopping; do not pad the audit')
        if not data['questions'] or any(not q['result'].strip() for q in data['questions']):
            raise ValueError('Final audit needs selected questions and their results or stop reasons')
        if any(s['status'] == 'planned' for s in data['sources']):
            raise ValueError('Resolve planned source attempts before finalizing')
        if not data['subject']['outcome'].strip() or not data['narrative']['business_context'].strip() or not data['narrative']['main_reason'].strip():
            raise ValueError('Final audit needs outcome, business context, and main reason')
    expected = calculate(data)
    if calculated and data['derived'] != expected:
        raise ValueError('Derived results are missing or stale; run calculate_audit.py')
    return expected


def rating(value, ceilings):
    if value is None:
        return None
    return next(i for i, ceiling in enumerate(ceilings, 1) if ceiling is None or value <= ceiling)


def calculate(data):
    config = data['config']
    candidates = sorted((o for o in data['opportunities'] if o['benefit_score'] is not None and o['confidence'] != 'low'), key=lambda o: (-o['benefit_score'], o['id']))[:config['headline_opportunity_count']]
    confidence_order = {'low': 0, 'medium': 1, 'high': 2}
    area_points = {'no_issue': 2, 'limited': 1, 'failed': 0}
    assessed = [w for w in data['website'] if w['result'] in area_points]
    applicable = [w for w in data['website'] if w['result'] != 'not_applicable']
    recommendations = []
    for rec in data['recommendations']:
        estimates = rec['estimates']
        values = [rating(estimates[field], config['implementation_ratings'][key]) for field, key in [('effort_hours', 'effort_hours_max'), ('setup_cost', 'setup_cost_max'), ('elapsed_days', 'elapsed_days_max')]]
        score = rec['benefit_score']
        priority = score / sum(values) if score is not None and all(v is not None for v in values) and rec['confidence'] != 'low' else None
        recommendations.append({'id': rec['id'], 'benefit_score': score, 'effort_rating': values[0], 'cost_rating': values[1], 'time_rating': values[2], 'priority': priority, 'dependencies': rec['dependencies']})
    ordered = []
    while recommendations:
        done = {r['id'] for r in ordered}
        ready = [r for r in recommendations if set(r['dependencies']) <= done]
        if not ready:
            raise ValueError('Recommendation dependency cycle or missing prerequisite')
        ready.sort(key=lambda r: (r['priority'] is None, -(r['priority'] or 0), r['effort_rating'] or math.inf, r['id']))
        item = ready[0]
        item['rank'] = len(ordered) + 1
        ordered.append(item)
        recommendations.remove(item)
    return {
        'opportunity_score': sum(o['benefit_score'] for o in candidates) / len(candidates) if candidates else None,
        'headline_confidence': min((o['confidence'] for o in candidates), key=confidence_order.get) if candidates else None,
        'contributors': [o['id'] for o in candidates],
        'website_score': 10 * sum(area_points[w['result']] for w in assessed) / (2 * len(assessed)) if assessed else None,
        'website_coverage': {'assessed': len(assessed), 'applicable': len(applicable), 'provisional': len(assessed) < len(applicable)},
        'recommendations': ordered,
    }


def init_audit(args):
    config = read_json(args.config)
    if args.overrides:
        config = merge(config, read_json(args.overrides))
    if args.currency:
        config['currency'] = args.currency
    check_config(config)
    depth = args.depth or config['default_audit_depth']
    if depth not in config['audit_depths']:
        raise ValueError('Unknown audit depth')
    site = args.site if '://' in args.site else 'https://' + args.site
    parsed = urlparse(site)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username:
        raise ValueError('Pass a company website using http or https')
    day = args.date or date.today().isoformat()
    date.fromisoformat(day)
    slug = re.sub('[^a-z0-9]+', '-', parsed.hostname.lower().removeprefix('www.')).strip('-')
    root = Path(args.root).resolve()
    if root == ROOT or root.is_relative_to(ROOT):
        raise ValueError('Save audits outside the installed skill directory; choose --root')
    root.mkdir(parents=True, exist_ok=True)
    for suffix in range(1, 10000):
        run = root / f'{slug}-{day}{"" if suffix == 1 else "-" + str(suffix)}'
        try:
            run.mkdir()
            break
        except FileExistsError:
            continue
    else:
        raise ValueError('No unused run directory available')
    (run / 'evidence').mkdir()
    data = {
        'schema_version': 1, 'status': 'in_progress', 'subject': {'company': args.company or parsed.hostname, 'site': site, 'date': day, 'outcome': args.outcome},
        'depth': depth, 'depth_defaulted': args.depth is None, 'config': config,
        'odoo': {'status': 'unknown', 'source_ids': [], 'note': 'Current use not established.'},
        'narrative': {'business_context': '', 'main_reason': '', 'deferred': [], 'follow_up': [], 'scope_reason': ''},
        **{name: [] for name in COLLECTIONS}, 'derived': None,
    }
    data['website'] = [{'id': f'W{i}', 'result': 'unknown', 'tasks': [], 'source_ids': [], 'finding_ids': [], 'note': 'Not assessed.'} for i in range(1, 6)]
    validate(data, run)
    write_json(run / 'audit.json', data)
    (run / 'report.md').write_text('# Audit in progress\n\nThe report will be generated from audit.json.\n', encoding='utf-8')
    return {'run': str(run), 'depth': depth, 'defaulted': data['depth_defaulted'], 'currency': config['currency'], 'source_allowance': config['audit_depths'][depth]['max_sources']}


def update_audit(args):
    run, data = load_run(args.run)
    patch = read_json(args.input)
    if not isinstance(patch, dict):
        raise ValueError('Patch must be a JSON object')
    if unresolved(data):
        if set(patch) != {'user_feedback'} or not isinstance(patch['user_feedback'], dict):
            raise ValueError('Paused: only recorded user_feedback may be applied before continuing')
        for source_id, text in patch['user_feedback'].items():
            source = next((s for s in data['sources'] if s['id'] == source_id and s['failure'] is not None), None)
            if source is None or not isinstance(text, str) or not text.strip():
                raise ValueError('Feedback needs the failed source ID and actual user response')
            source['user_feedback'] = text
        data['status'] = 'paused' if unresolved(data) else 'in_progress'
    else:
        allowed = set(COLLECTIONS) | {'narrative', 'odoo', 'subject', 'defer_questions'}
        if not set(patch) <= allowed:
            raise ValueError('Patch may update records, narrative, odoo, or subject only')
        for item in patch.get('defer_questions', []):
            if not isinstance(item, dict) or set(item) != {'id', 'reason'} or not isinstance(item['reason'], str) or not item['reason'].strip():
                raise ValueError('defer_questions needs id and a nonempty reason')
            question = next((q for q in data['questions'] if q['id'] == item['id']), None)
            if question is None:
                raise ValueError('Cannot defer an unselected question')
            data['narrative']['deferred'].append(question['id'] + ': ' + question['task'] + '. Previous result: ' + (question['result'] or 'Unfinished') + '. Reason: ' + item['reason'])
            data['questions'].remove(question)
        for key, value in patch.items():
            if key == 'defer_questions':
                continue
            if key in COLLECTIONS:
                if not isinstance(value, list) or len({r['id'] for r in value}) != len(value):
                    raise ValueError(f'{key}: supply a list with distinct IDs')
                old = {r['id']: r for r in data[key]}
                for record in value:
                    if key == 'sources' and record.get('failure') is not None and record['id'] not in old:
                        if record.get('user_feedback'):
                            raise ValueError('Record a new tool failure without pre-filled user feedback')
                        if set(patch) != {'sources'}:
                            raise ValueError('Record the tool failure alone, then pause for feedback')
                    if key == 'sources' and record['id'] in old:
                        # Failed reads remain immutable; a retry is a new, budgeted attempt.
                        if old[record['id']]['status'] != 'planned' and record != old[record['id']]:
                            raise ValueError('Resolved source attempts are immutable; record a new ID for a retry')
                    old[record['id']] = merge(old[record['id']], record) if record['id'] in old else record
                data[key] = list(old.values())
            else:
                if key == 'subject' and not set(value) <= {'company', 'outcome'}:
                    raise ValueError('Only subject company and outcome may change')
                if key == 'narrative' and 'deferred' in value:
                    history = [item for item in data['narrative']['deferred'] if re.match(r'^Q[0-9]+: ', item)]
                    value = dict(value, deferred=list(dict.fromkeys(history + value['deferred'])))
                data[key] = merge(data[key], value)
        data['status'] = 'paused' if unresolved(data) else 'in_progress'
    data['derived'] = None
    validate(data, run)
    write_json(run / 'audit.json', data)
    return {'status': data['status'], 'counts': {k: len(data[k]) for k in COLLECTIONS}, 'sources_remaining': data['config']['audit_depths'][data['depth']]['max_sources'] - len([s for s in data['sources'] if s['status'] != 'skipped']), 'failed_sources_awaiting_user': [s['id'] for s in unresolved(data)]}


def text(value):
    return html.escape(str(value), quote=False).replace('|', '\\|').replace('\n', '<br>')


def table(headers, rows, anchors=None):
    lines = ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
    for index, row in enumerate(rows):
        cells = [text(c) for c in row]
        if anchors:
            cells[0] = f'<a id="{anchors[index].lower()}"></a> ' + cells[0]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)



def score(value):
    return 'Not scored' if value is None else f'{value:.1f}/10'


def refs(values):
    return ', '.join(f'[{v}](#{v.lower()})' if re.fullmatch('[SGHOWRQ][0-9]+', v) else v for v in values) or 'Not established'


def render(data, run):
    """Build report tables in code; explanations come from the recorded assessment."""
    result = data['derived'] or calculate(data)
    subject = data['subject']
    recs = {r['id']: r for r in data['recommendations']}
    questions = {q['id']: q for q in data['questions']}
    scope = data['config']['audit_depths'][data['depth']]
    topics = ', '.join(q['perspective'] for q in data['questions']) or 'No completed check recorded'
    read_sources = [source for source in data['sources'] if source['status'] in ('read', 'partial') and source['failure'] is None]
    source_names = ', '.join(source['title'] for source in read_sources[:3])
    if len(read_sources) > 3:
        source_names += f", and {len(read_sources) - 3} other sources listed in section 8"
    review_scope = topics + '.'
    source_scope = (f"{len(read_sources)} {('supplied record' if len(read_sources) == 1 else 'supplied records') if all(source['method'] == 'provided' for source in read_sources) else ('source' if len(read_sources) == 1 else 'sources')}: {source_names}." if read_sources else 'No source could be read; see the access limits in section 4.')
    if data['narrative'].get('scope_reason'):
        review_scope += ' Reason for the narrower scope: ' + data['narrative']['scope_reason']
    ordered = [recs[r['id']] for r in result['recommendations']]
    contributor_rows = [[o['id'] + ': ' + o['summary'], refs(o['finding_ids'] + o['hypothesis_ids']), score(o['benefit_score']), o['confidence'] + ': ' + o['confidence_reason']] for o in data['opportunities']]
    first = ordered[0]['title'] if ordered else 'No specific change is recommended from this review.'
    if ordered and ordered[0]['confidence'] == 'low':
        first = 'Confirm ' + refs(ordered[0]['hypothesis_ids']) + ' before deciding on ' + ordered[0]['title']
    opportunity_details = []
    for o in data['opportunities']:
        opportunity_details.append(f"<a id=\"{o['id'].lower()}\"></a>\n\n### {text(o['id'])}. {text(o['summary'])}\n\n" + '\n\n'.join(f'**{label}:** {text(value or "Not established")}' for label, value in [
            ('Perspectives used', '\n'.join(questions[q]['perspective'] + ': ' + questions[q]['task'] + ' (' + refs([q]) + ')' for q in o.get('question_ids', [])) or 'Not recorded'), ('Where the change belongs', o.get('affected_area', 'Not recorded')), ('Who is affected and what they are doing', o['task']), ('Current steps', o['current_steps']), ('What already works', o['works']), ('What was found', '\n'.join(f['summary'] for f in data['findings'] if f['id'] in o['finding_ids'])), ('Evidence links', refs(o['finding_ids'] + o['hypothesis_ids'] + o['source_ids'])), ('How this could help', o['benefit_reason']), *([('Example (illustration)', o['benefit_example'])] if o.get('benefit_example') else []), ('Other explanations', '\n'.join(o['alternatives'])), ('Next check', o['next_check'])]))
    finding_rows = [[f['id'] + ': ' + f['status'] + ', severity ' + f['severity'], f['summary'] + (' Effect: ' + f['effect'] if f['effect'] else ''), refs(f['source_ids']), f['limitations'] or 'No further limitation recorded'] for f in data['findings']]
    finding_rows += [[h['id'] + ': hypothesis', h['summary'], refs(h['source_ids']), '\n'.join(h['alternatives']) + '\nNext check: ' + h['next_check']] for h in data['hypotheses']]
    area_names = {'W1': 'Information', 'W2': 'Navigation', 'W3': 'Completing actions', 'W4': 'Readability and access', 'W5': 'Reliability'}
    result_names = {'no_issue': 'No problem found in the checks performed', 'limited': 'Task works, with a problem', 'failed': 'A necessary task failed', 'unknown': 'Not assessed', 'not_applicable': 'Not applicable'}
    points = {'no_issue': '2/2', 'limited': '1/2', 'failed': '0/2', 'unknown': 'unscored', 'not_applicable': 'excluded'}
    website_rows = [[area_names[w['id']] + ' (' + w['id'] + '): ' + result_names[w['result']] + ', ' + points[w['result']], '; '.join(w['tasks']) or 'Not assessed', refs(w['finding_ids'] + w['source_ids']), w['note']] for w in data['website']]
    recommendation_rows, recommendation_details = [], []
    currency = data['config']['currency']
    for derived, rec in zip(result['recommendations'], ordered):
        estimates = rec['estimates']
        amounts = ', '.join(f'{label}: {estimates[key] if estimates[key] is not None else "unknown"}' for label, key in [('hours', 'effort_hours'), (currency + ' setup', 'setup_cost'), ('elapsed days', 'elapsed_days')])
        priority = f"{derived['priority']:.2f}" if derived['priority'] is not None else 'Not calculated'
        recommendation_rows.append([derived['rank'], rec['id'] + ': ' + rec['title'] + ' (' + refs(rec['finding_ids'] + rec['hypothesis_ids']) + ')', score(rec['benefit_score']), amounts + '; priority ' + priority, (', '.join(rec['resources']) or 'Not established') + '; prerequisites: ' + (refs(rec['dependencies']) if rec['dependencies'] else 'None')])
        options = '\n'.join(f"{index}. {text(option)}" for index, option in enumerate(rec['options'], 1)) or 'Needs investigation'
        recommendation_details.append(f"<a id=\"{rec['id'].lower()}\"></a>\n\n### {text(rec['id'])}. {text(rec['title'])}\n\n{text(rec['why'])}\n\n**Options in recommended order:**\n\n{options}\n\n**Estimate basis:** {text(rec['estimate_basis'] or 'Not established')} ({text(currency)} setup costs).\n\n**Ratings and priority:** effort {derived['effort_rating'] or 'unknown'}, cost {derived['cost_rating'] or 'unknown'}, time {derived['time_rating'] or 'unknown'}; priority {priority}.\n\n**Success measure:** {text(rec['success_measure'])}")
    coverage = result['website_coverage']
    contributors = ', '.join(result['contributors']) or 'none'
    method_names = {'browser': 'Opened in a browser', 'search': 'Search results', 'provided': 'Supplied information'}
    status_names = {'planned': 'Not yet read', 'read': 'Read', 'partial': 'Partly read', 'unread': 'Could not read', 'skipped': 'Skipped'}
    source_details = []
    for s in data['sources']:
        label = f"{s['id']}: {s['title']}"
        if s['url'].startswith(('https://', 'http://')):
            label += ' ' + s['url']
        source_details.append([label, method_names[s['method']], status_names[s['status']] + ', ' + s['accessed'], s['note'] + (f" Failure: {s['failure']}. User feedback: {s['user_feedback'] or 'awaiting response'}." if s['failure'] else '')])
    source_exceptions = [row for row, source in zip(source_details, data['sources']) if source['status'] != 'read' or source['failure'] is not None]
    methods = ', '.join(sorted({method_names[source['method']] for source in data['sources']})) or 'None'
    source_coverage = table(['Source attempted', 'Method', 'Result and date', 'Limitation and user feedback'], source_exceptions) if source_exceptions else 'All recorded sources were read. Methods: ' + methods + '. The source register follows in section 8; full attempt notes are saved in audit.json.'
    inspected_methods = {source['method'] for source in data['sources'] if source['status'] in ('read', 'partial') and source['failure'] is None}
    inputs = [label for method, label in [('browser', 'website pages'), ('search', 'search results'), ('provided', 'information supplied for the review')] if method in inspected_methods]
    examined = ', '.join(inputs[:-1]) + ' and ' + inputs[-1] if len(inputs) > 1 else (inputs[0] if inputs else 'the information available for this review')
    report_purpose = 'This report examines ' + examined + ' to identify problems customers or staff may encounter and changes that could improve daily work. It explains what was found, why it might matter, and which changes to consider first.'
    has_priorities = any(rec['priority'] is not None for rec in result['recommendations'])
    if has_priorities:
        ranking_intro = 'The priority number helps choose what to do first: higher means more potential benefit relative to work, setup cost, and delivery time. Those requirements are each rated from 1 (least demanding) to 5 (most demanding).'
        ranking_reason = 'The order balances likely benefit against work, setup cost, and delivery time. Required earlier steps come first; equally ranked actions favor less work.'
    else:
        ranking_intro = 'These are proposed next steps. No numerical priority was calculated because the benefit or implementation estimates are incomplete.'
        ranking_reason = 'No numerical comparison is available. Confirm the missing benefit, work, setup-cost, or delivery-time information before choosing implementation work.'
    narrative = data['narrative']
    contributing = [o for o in data['opportunities'] if o['id'] in result['contributors']]
    weakest = [o for o in contributing if o['confidence'] == result['headline_confidence']]
    confidence_reason = weakest[0]['confidence_reason'] if weakest else 'There is not enough information to score the likely benefit of any improvement.'
    confidence_fact = next((finding['summary'] for finding in data['findings'] if weakest and finding['id'] == weakest[0].get('confidence_finding_id')), '')
    confidence_meanings = {'high': 'The evidence establishes the problem and its likely business effect.', 'medium': 'There is evidence of a problem, but its business effect is still uncertain.', None: ''}
    confidence_text = ((result['headline_confidence'] or 'Not enough information').capitalize() + '. ' + confidence_meanings.get(result['headline_confidence'], '') + ' ' + confidence_fact + ' ' + confidence_reason).strip()
    odoo_text = {'unknown': 'We could not confirm whether this business uses Odoo.', 'uses_odoo': 'The evidence confirms that this business uses Odoo.', 'not_using_odoo': 'The evidence indicates that this business does not use Odoo.'}[data['odoo']['status']]
    if data['odoo']['source_ids']:
        odoo_text += ' ' + refs(data['odoo']['source_ids'])
    replacements = {
        '{{COMPANY}}': text(subject['company']),
        '{{REPORT_PURPOSE}}': text(report_purpose),
        '{{BUSINESS_CUSTOMERS_AND_PURPOSE_IN_TWO_SENTENCES}}': text(narrative['business_context'] or 'Business context not established.') + '\n\nRequested outcome: ' + text(subject['outcome'] or 'Not supplied'),
        '{{SCORE_OR_NOT_SCORED}}': score(result['opportunity_score']),
        '{{LEVEL_AND_REASON}}': text(confidence_text),
        '{{DATE}}': subject['date'],
        '{{CHOSEN_ROUTE_SELECTED_INVESTIGATIONS_AND_MAIN_LIMIT}}': text(review_scope),
        '{{SOURCES_REVIEWED}}': text(source_scope),
        '{{ACTUAL_RUN_DIRECTORY_AND_EVIDENCE_LINK}}': f'`{run}`; [evidence](evidence/)',
        '{{MAIN_REASON_FOR_THE_RESULT}}': text(narrative['main_reason'] or 'Assessment unfinished.'),
        '{{ONE_CONCRETE_NEXT_ACTION}}': text(first),
        '{{STATUS_AND_SOURCE}}': text(odoo_text),
        '{{TOP_THREE_SCORES_OR_FEWER_THEIR_AVERAGE_AND_CONTRIBUTING_COUNT_OR_REASON_NOT_SCORED}}': text(f"Average of {len(result['contributors'])} scored improvement{'s' if len(result['contributors']) != 1 else ''} ({contributors}); input score{'s' if len(result['contributors']) != 1 else ''}: " + ', '.join(str(o['benefit_score']) for o in data['opportunities'] if o['id'] in result['contributors']) if result['contributors'] else 'No opportunity has enough supported benefit evidence for a score.'),
        '{{COVERAGE}}': '',
        '{{AREAS_AND_REASONS}}': '\n'.join('- ' + text(item) for item in narrative['deferred']) or 'No additional deferred areas recorded; scope is limited to selected tasks.',
        '{{SOURCES_INSPECTED_VERSUS_LIMIT_AND_QUESTIONS_UNFINISHED}}': f"{len([s for s in data['sources'] if s['status'] != 'skipped'])} of {data['config']['audit_depths'][data['depth']]['max_sources']} pages or sources recorded; question results are listed above.",
        '{{NEXT_ACTION_TIES_AND_DEPENDENCIES}}': text(first.rstrip('.')) + '. ' + ranking_reason,
        '{{LINK_TO_SAVED_AUDIT_JSON}}': '[audit.json](audit.json)',
    }
    template = (ROOT / 'assets/report-template.md').read_text(encoding='utf-8')
    template = re.sub(r'<!--.*?-->\s*', '', template, flags=re.S)
    def section(number, content):
        replacements['{{SECTION_' + str(number) + '}}'] = content
    # ponytail: repeatable section rendering keeps the report and JSON in agreement.
    section(1, table(['Opportunity', 'Evidence', 'Score', 'Confidence and main unknown'], contributor_rows) + '\n\n**Calculation:** ' + replacements['{{TOP_THREE_SCORES_OR_FEWER_THEIR_AVERAGE_AND_CONTRIBUTING_COUNT_OR_REASON_NOT_SCORED}}'])
    section(2, '\n\n'.join(opportunity_details) or 'No improvement could be identified from the information examined.')
    if not coverage['assessed']:
        section(3, 'No website task was assessed in this review, so no website-health score was assigned. The sources and limits are listed in section 4.')
    else:
        section(3, f"**Website health:** {score(result['website_score'])}; {coverage['assessed']} of {coverage['applicable']} applicable areas assessed{' (provisional)' if coverage['provisional'] else ''}. Higher means fewer demonstrated issues within this scope.\n\n" + table(['Area and result', 'Tested tasks', 'Evidence', 'Reason and limits'], website_rows) + '\n\nCalculation: ' + (f"10 × {sum({'no_issue': 2, 'limited': 1, 'failed': 0}.get(w['result'], 0) for w in data['website'])} earned points / {2 * coverage['assessed']} available points = {score(result['website_score'])}. Unknowns are unscored." if coverage['assessed'] else 'Not scored: no area had sufficient evidence.'))
    section(4, table(['Perspective', 'Question and task', 'Why selected', 'What was found or why the check stopped'], [[q['perspective'], q['id'] + ': ' + q['task'], q['reason'], q['result'] or 'Unfinished'] for q in data['questions']], [q['id'] for q in data['questions']]) + '\n\n**Important areas deferred:**\n\n' + replacements['{{AREAS_AND_REASONS}}'] + '\n\n**Research budget:** ' + replacements['{{SOURCES_INSPECTED_VERSUS_LIMIT_AND_QUESTIONS_UNFINISHED}}'] + '\n\n' + source_coverage)
    section(5, table(['ID and status', 'Finding or hypothesis', 'Evidence', 'What remains unknown'], finding_rows, [r['id'] for r in data['findings'] + data['hypotheses']]))
    section(6, ranking_intro + '\n\n' + table(['Rank', 'Action and findings', 'Benefit', 'Effort, cost, time', 'People and prerequisites'], recommendation_rows) + '\n\n**Why this action comes first:** ' + replacements['{{NEXT_ACTION_TIES_AND_DEPENDENCIES}}'] + '\n\n' + '\n\n'.join(recommendation_details))
    section(7, table(['Question', 'Answer or needed evidence', 'Who or what can answer it', 'Decision affected'], [[r['question'], r['answer'] or 'Open', r['resolver'], r['decision']] for r in narrative['follow_up']]) if narrative['follow_up'] else 'No additional answers recorded; opportunity-specific next checks appear in section 2.')
    source_rows = []
    for source in data['sources']:
        title = '[' + source['title'].replace('[', '').replace(']', '') + '](' + source['url'] + ')' if source['url'].startswith(('http://', 'https://')) else source['title']
        saved = ' '.join('[saved evidence](' + filename.replace(' ', '%20') + ')' for filename in source['evidence_files'])
        supports = [r['id'] for collection in ('findings', 'hypotheses', 'opportunities', 'recommendations') for r in data[collection] if source['id'] in r.get('source_ids', [])]
        source_rows.append([source['id'] + ': ' + title + ' ' + saved, method_names[source['method']] + ', ' + status_names[source['status']], 'Published: ' + (source['published'] or 'unknown') + '; accessed: ' + source['accessed'], refs(supports) if supports else 'Context or discovery only'])
    section(8, table(['Source', 'How it was read', 'Dates', 'Where it is used in this report'], source_rows, [source['id'] for source in data['sources']]) + '\n\n**Structured findings and scores:** [audit.json](audit.json)\n\n[Saved evidence folder](evidence/)')
    urgent = [f for f in data['findings'] if f['severity'] == 'critical' and f['status'] != 'unknown']
    replacements['{{URGENT_FINDINGS}}'] = '**Urgent findings:** ' + text('; '.join(f['id'] + ': ' + f['summary'] for f in urgent)) if urgent else ''
    tokens = set(re.findall(r'\{\{[A-Z0-9_]+\}\}', template))
    required = {'{{SECTION_' + str(i) + '}}' for i in range(1, 9)} | {'{{REPORT_PURPOSE}}', '{{COMPANY}}', '{{SCORE_OR_NOT_SCORED}}', '{{LEVEL_AND_REASON}}', '{{CHOSEN_ROUTE_SELECTED_INVESTIGATIONS_AND_MAIN_LIMIT}}', '{{URGENT_FINDINGS}}'}
    if not required <= tokens or not tokens <= set(replacements):
        raise ValueError('Report template has missing required blocks or unknown fields')
    # One pass preserves literal template-like text quoted as website evidence.
    return re.sub(r'\{\{[A-Z0-9_]+\}\}', lambda match: replacements[match.group()], template)


def record_template(collection):
    schema = read_json(ROOT / 'assets/audit.schema.json')
    def blank(spec):
        if '$ref' in spec:
            return blank(schema['$defs'][spec['$ref'].split('/')[-1]])
        if 'enum' in spec:
            return next((v for v in (None, 'unknown', 'low') if v in spec['enum']), '')
        kind = spec.get('type')
        if isinstance(kind, list) and 'null' in kind:
            return None
        if kind == 'object':
            return {key: blank(value) for key, value in spec['properties'].items()}
        return [] if kind == 'array' else ''
    return {collection: [blank(schema['properties'][collection]['items'])]}


def cli(command):
    parser = argparse.ArgumentParser(description=__doc__)
    if command == 'init':
        parser.add_argument('site')
        parser.add_argument('--config', default=str(ROOT / 'config.json'))
        parser.add_argument('--overrides')
        parser.add_argument('--currency')
        parser.add_argument('--depth', choices=['quick', 'focused', 'broader'])
        parser.add_argument('--date')
        parser.add_argument('--company')
        parser.add_argument('--outcome', default='')
        parser.add_argument('--root', default='./odoo-opportunity-audits')
    else:
        parser.add_argument('run', nargs='?' if command == 'update' else None)
        if command == 'update':
            parser.add_argument('--input')
            parser.add_argument('--template', choices=COLLECTIONS)
        if command == 'calculate':
            parser.add_argument('--check', action='store_true')
        if command == 'render':
            parser.add_argument('--draft', action='store_true')
        if command == 'validate':
            parser.add_argument('--stage', choices=['draft', 'final'], default='draft')
    args = parser.parse_args()
    try:
        if command == 'init':
            output = init_audit(args)
        elif command == 'update':
            if args.template:
                output = record_template(args.template)
            elif not args.run or not args.input:
                raise ValueError('Pass a run and --input patch.json, or use --template COLLECTION')
            else:
                output = update_audit(args)
        else:
            run, data = load_run(args.run)
            if command == 'calculate':
                if data['status'] == 'paused':
                    raise ValueError('Paused: wait for user feedback before calculation')
                result = validate(data, run, calculated=args.check)
                if not args.check:
                    data['derived'] = result
                    write_json(run / 'audit.json', data)
                output = result
            elif command == 'render':
                validate(data, run, final=not args.draft, calculated=True)
                if not args.draft:
                    data['status'] = 'complete'
                report = render(data, run)
                if (run / 'report.md').resolve().parent != run:
                    raise ValueError('report.md must remain inside the run directory')
                (run / 'report.md').write_text(report, encoding='utf-8')
                write_json(run / 'audit.json', data)
                output = {'report': str(run / 'report.md'), 'status': data['status']}
            else:
                final = args.stage == 'final'
                validate(data, run, final=final, calculated=final)
                if final and (data['status'] != 'complete' or (run / 'report.md').read_text(encoding='utf-8') != render(data, run)):
                    raise ValueError('Report is missing, incomplete, or differs from audit.json; render it again')
                output = {'valid': True, 'stage': args.stage, 'status': data['status']}
        print(json.dumps(output, ensure_ascii=False, allow_nan=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError, StopIteration) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=False), file=__import__('sys').stderr)
        return 1

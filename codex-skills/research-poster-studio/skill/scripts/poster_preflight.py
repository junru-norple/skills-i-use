#!/usr/bin/env python3
"""Read-only geometry and record consistency checks; not a visual/factual audit."""
import argparse
import json
import math
from pathlib import Path
import sys


def positive(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value > 0


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def geometry(width, height, ppi, margin):
    if not all(positive(v) for v in (width, height, ppi)):
        raise ValueError('Width, height and ppi must be finite positive numbers.')
    if not math.isfinite(margin) or margin < 0 or 2 * margin >= min(width, height):
        raise ValueError('Margin must be nonnegative and leave a positive usable area.')
    return {
        'trim_mm': [width, height],
        'pdf_points': [round(width * 72 / 25.4, 4), round(height * 72 / 25.4, 4)],
        'raster_pixels_at_requested_ppi': [round(width * ppi / 25.4), round(height * ppi / 25.4)],
        'requested_ppi': ppi,
        'orientation': 'landscape' if width > height else 'portrait' if height > width else 'square',
        'usable_mm': [width - 2 * margin, height - 2 * margin],
        'note': 'Arithmetic only; verify actual exported trim size, legibility, fonts and platform limits.'
    }


def check_record(data):
    errors, warnings, raster = [], [], []
    if not isinstance(data, dict):
        return {'mechanical_pass': False, 'errors': ['Record must be an object.'], 'warnings': [], 'raster_assets': []}

    def obj(value, label):
        if not isinstance(value, dict):
            errors.append(label + ' must be an object.')
            return {}
        return value

    def array(value, label):
        if not isinstance(value, list):
            errors.append(label + ' must be an array.')
            return []
        return value

    def ids(items, label):
        result = set()
        for item in items:
            if not isinstance(item, dict) or not nonempty(item.get('id')):
                errors.append(label + ' entries require a nonempty id.')
                continue
            if item['id'] in result:
                errors.append(label + ' contains duplicate id: ' + item['id'])
            result.add(item['id'])
        return result

    status = data.get('status')
    if status not in ('draft', 'self_checked', 'awaiting_user_review', 'blocked', 'accepted', 'cancelled'):
        errors.append('Invalid status.')
    if not nonempty(data.get('version')):
        errors.append('version must be nonempty.')
    page = obj(data.get('page'), 'page')
    for field in ('width_mm', 'height_mm'):
        if not positive(page.get(field)):
            errors.append('page.' + field + ' must be finite and positive.')
    sources = array(data.get('sources', []), 'sources')
    source_ids = ids(sources, 'sources')
    for source in sources:
        if isinstance(source, dict) and not nonempty(source.get('locator')):
            errors.append('Each source needs a locator.')
    claims = array(data.get('claims', []), 'claims')
    ids(claims, 'claims')
    for claim in claims:
        if not isinstance(claim, dict):
            continue
        label = str(claim.get('id', '?'))
        if not nonempty(claim.get('text')):
            errors.append(label + ': claim text required.')
        state = claim.get('status')
        if state not in ('verified', 'qualified', 'unresolved'):
            errors.append(label + ': invalid claim status.')
        refs = array(claim.get('source_ids', []), label + '.source_ids')
        if state in ('verified', 'qualified') and not refs:
            errors.append(label + ': supported claim requires sources.')
        for ref in refs:
            if not isinstance(ref, str) or ref not in source_ids:
                errors.append(label + ': unknown source reference ' + repr(ref))
        if state == 'qualified' and not nonempty(claim.get('qualification')):
            errors.append(label + ': qualification required.')
        if not isinstance(claim.get('displayed', True), bool):
            errors.append(label + ': displayed must be boolean.')
        if state == 'unresolved' and claim.get('displayed', True):
            errors.append(label + ': unresolved claim cannot be presented as a settled poster claim.')
    assets = array(data.get('assets', []), 'assets')
    ids(assets, 'assets')
    for asset in assets:
        if not isinstance(asset, dict):
            continue
        label = str(asset.get('id', '?'))
        if asset.get('kind') not in ('raster', 'vector', 'text'):
            errors.append(label + ': invalid asset kind.')
        if asset.get('kind') == 'raster':
            fields = ('pixel_width', 'pixel_height', 'width_mm', 'height_mm')
            if not all(positive(asset.get(f)) for f in fields):
                errors.append(label + ': raster pixel and placed dimensions must be positive.')
                continue
            ppi_x = asset['pixel_width'] * 25.4 / asset['width_mm']
            ppi_y = asset['pixel_height'] * 25.4 / asset['height_mm']
            raster.append({'id': label, 'effective_ppi_x': round(ppi_x, 2), 'effective_ppi_y': round(ppi_y, 2)})
            if min(ppi_x, ppi_y) < 150:
                warnings.append(label + ': below 150 effective ppi; judge content and printer requirements.')
            if abs(ppi_x / ppi_y - 1) > 0.02:
                warnings.append(label + ': pixel and placement aspect ratios differ; check cropping/distortion.')
    checks = obj(data.get('checks', {}), 'checks')
    for key, value in checks.items():
        if value not in ('pass', 'fail', 'not_checked'):
            errors.append(str(key) + ': invalid check result.')
    required_checks = array(data.get('required_checks', []), 'required_checks')
    required_deliverables = array(data.get('required_deliverables', []), 'required_deliverables')
    deliverables = obj(data.get('deliverables', {}), 'deliverables')
    ready = status in ('self_checked', 'awaiting_user_review', 'accepted')
    if 'corpus' in data:
        corpus = obj(data['corpus'], 'corpus')
        if not nonempty(corpus.get('task_id')):
            errors.append('corpus.task_id required for source isolation.')
        if ready and corpus.get('scan_state') != 'complete':
            errors.append('Large-corpus ready states require a completed inventory of the declared accessible scope.')
        if ready and not nonempty(corpus.get('coverage_note')):
            errors.append('Large-corpus ready states require a coverage note identifying unread/excluded material.')
        for gap in array(corpus.get('material_gaps', []), 'corpus.material_gaps'):
            gap = obj(gap, 'material gap')
            if gap.get('status') not in ('open', 'resolved', 'disclosed_limitation'):
                errors.append('Invalid material gap status.')
            if ready and (gap.get('status') == 'open' or not nonempty(gap.get('resolution'))):
                errors.append('Unresolved material source gap blocks ready state; resolve or disclose its effect on the conclusion.')
        if ready and checks.get('source_freshness') != 'pass':
            errors.append('Large-corpus evidence needs an actual source freshness check before delivery.')
    if 'reader_questions' in data:
        questions = array(data['reader_questions'], 'reader_questions')
        if ready and len(questions) < 3:
            errors.append('Reader check requires at least 3 source-grounded questions.')
        for q in questions:
            q = obj(q, 'reader question')
            if ready and (not nonempty(q.get('question')) or not nonempty(q.get('poster_answer')) or not nonempty(q.get('poster_location'))):
                errors.append('Reader question needs a question, answer recoverable from the poster, and actual poster location.')
    if ready and (not required_checks or not required_deliverables):
        errors.append('Ready states require declared checks and deliverables.')
    for key in required_checks:
        if not nonempty(key):
            errors.append('required_checks must contain nonempty strings.')
        elif ready and checks.get(key) != 'pass':
            errors.append('Required check not passed: ' + key)
    for key in required_deliverables:
        if not nonempty(key):
            errors.append('required_deliverables must contain nonempty strings.')
        elif ready and not nonempty(deliverables.get(key)):
            errors.append('Required deliverable missing: ' + key)
    if checks.get('dimensions') == 'pass' or 'observed_page' in data:
        observed = obj(data.get('observed_page'), 'observed_page')
        for field in ('width_mm', 'height_mm'):
            if not positive(observed.get(field)):
                errors.append('observed_page.' + field + ' must be finite and positive.')
            elif positive(page.get(field)) and abs(observed[field] - page[field]) > 0.5:
                errors.append('Observed trim size differs from requested ' + field + ' by more than 0.5 mm.')
    if status == 'accepted':
        approval = obj(data.get('user_approval'), 'user_approval')
        if approval.get('accepted') is not True or approval.get('version') != data.get('version'):
            errors.append('Accepted state requires explicit approval of this version.')
        if data.get('saved') is not True:
            errors.append('Accepted state requires saved: true.')
    return {'mechanical_pass': not errors, 'errors': errors, 'warnings': warnings, 'raster_assets': raster,
            'scope': 'Record consistency only; factual, visual, file existence and user-approval authenticity remain external checks.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    geom = sub.add_parser('geometry')
    geom.add_argument('--width-mm', type=float, required=True)
    geom.add_argument('--height-mm', type=float, required=True)
    geom.add_argument('--ppi', type=float, default=150)
    geom.add_argument('--margin-mm', type=float, default=0)
    check = sub.add_parser('check')
    check.add_argument('record', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'geometry':
            result = geometry(args.width_mm, args.height_mm, args.ppi, args.margin_mm)
            code = 0
        else:
            result = check_record(json.loads(args.record.read_text(encoding='utf-8')))
            code = 0 if result['mechanical_pass'] else 1
    except (OSError, ValueError, TypeError) as exc:
        result, code = {'error': str(exc)}, 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == '__main__':
    sys.exit(main())

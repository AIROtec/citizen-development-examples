"""Check fixed workshop agenda rules; never judge meeting usefulness or write files."""
import argparse
import json
from pathlib import Path
import sys


def check(brief, agenda):
    if not isinstance(brief, dict) or not isinstance(agenda, list) or not agenda:
        raise ValueError('Expected a brief object and a nonempty agenda list')
    budget = brief.get('meeting_minutes')
    required = brief.get('required_topic_ids')
    if type(budget) is not int or budget <= 0:
        raise ValueError('meeting_minutes must be a positive integer')
    if not isinstance(required, list) or not required or any(
        not isinstance(value, str) or not value.strip() for value in required
    ) or len(set(required)) != len(required):
        raise ValueError('required_topic_ids must contain unique nonempty strings')
    ids = set()
    for row in agenda:
        if not isinstance(row, dict):
            raise ValueError('Every agenda item must be an object')
        identifier, title = row.get('id'), row.get('topic')
        if not isinstance(identifier, str) or not identifier.strip() or identifier in ids:
            raise ValueError('Agenda IDs must be unique nonempty strings')
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f'{identifier}: topic must be nonempty text')
        start, end = row.get('start_minute'), row.get('end_minute')
        if type(start) is not int or type(end) is not int or start < 0 or end <= start:
            raise ValueError(f'{identifier}: supply integer start/end minutes with 0 <= start < end')
        ids.add(identifier)
    total_minutes = sum(item['end_minute'] - item['start_minute'] for item in agenda)
    errors = []
    if total_minutes != budget:
        errors.append(f'Scheduled {total_minutes} minutes; required {budget}')
    missing = sorted(set(required) - ids)
    if missing:
        errors.append('Missing required topic IDs: ' + ', '.join(missing))
    ordered = sorted(agenda, key=lambda row: (row['start_minute'], row['end_minute']))
    covered_until = 0
    for row in ordered:
        start, end = row['start_minute'], row['end_minute']
        if start < covered_until:
            errors.append(f"{row['id']}: overlaps an earlier interval")
        elif start > covered_until:
            errors.append(f'Unallocated minutes: {covered_until} to {start}')
        if end > budget:
            errors.append(f"{row['id']}: ends after the {budget}-minute limit")
        covered_until = max(covered_until, end)
    if covered_until < budget:
        errors.append(f'Unallocated minutes: {covered_until} to {budget}')
    return {'fixed_checks_passed': not errors, 'scheduled_minutes': total_minutes,
            'meeting_minutes': budget, 'missing_topic_ids': missing, 'errors': errors,
            'human_review': 'Check usefulness, intended outcome and actual commitments separately'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--brief', type=Path, required=True)
    parser.add_argument('--agenda', type=Path, required=True)
    args = parser.parse_args()
    try:
        brief = json.loads(args.brief.read_text(encoding='utf-8-sig'))
        agenda = json.loads(args.agenda.read_text(encoding='utf-8-sig'))
        result = check(brief, agenda)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
        print(json.dumps({'fixed_checks_passed': False, 'input_error': str(error)}))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result['fixed_checks_passed'] else 1


if __name__ == '__main__':
    sys.exit(main())

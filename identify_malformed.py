import csv

path = 'zendesk_tickets_merged_hashed.csv'
malformed_rows = []

# Read with standard csv reader to detect field count issues
with open(path, 'r', encoding='latin-1', newline='') as f:
    reader = csv.reader(f)
    header = next(reader)
    expected_fields = len(header)
    print(f'Expected {expected_fields} fields per row')
    print(f'Header: {header}')
    print()
    
    for row_num, row in enumerate(reader, start=2):
        if len(row) != expected_fields:
            malformed_rows.append({
                'row_num': row_num,
                'field_count': len(row),
                'sample': row[:5] if len(row) >= 5 else row
            })

print(f'Total malformed rows: {len(malformed_rows)}')
print()

if malformed_rows:
    print('First 20 malformed rows:')
    for m in malformed_rows[:20]:
        print(f"  Line {m['row_num']}: {m['field_count']} fields (expected {expected_fields})")
        print(f"    Sample: {m['sample']}")
        print()

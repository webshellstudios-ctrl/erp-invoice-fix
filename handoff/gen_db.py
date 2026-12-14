import re
rows = [l.rstrip('\n').split('\t') for l in open('/app/handoff/db_inventory.txt')]
head, rows = rows[0][0], rows[1:]
SENSITIVE = re.compile(r'password|aadhar|aadhaar|pan_|pan,|bank|ifsc|account_number|salary|phone|email|address|dob|date_of_birth|face|embedding|token|secret|api_key|otp|backup_code|gstin|guardian|ip_address|card|measurement', re.I)
out = ["# Database Inventory (preview database)", "",
       f"Captured 2026-12-14 from the preview MongoDB (`{head}`). Collection names, approximate document counts, number of distinct `tenant_id` values, "
       "indexes, and the union of field names seen in up to 20 sample documents. **No record values were read into this document.**", "",
       "`Sensitive?` is a heuristic flag based on field names only (personal, financial, credential or biometric data). Confirm manually.", "",
       "Index notes: indexes are created by application code at startup (`create_index` calls — 68 in `backend/server.py`, others in `inventory_service.py`, `gst_automation.py`, `task_management.py` and the agent modules). There is no separate migration tool.", "",
       "| Collection | Docs | Tenants | Sensitive? | Indexes (besides _id) | Fields seen |", "|---|---|---|---|---|---|"]
for r in rows:
    name, cnt, ten, idx, fields = r[0], r[1], r[2].split('=')[1], r[3].split('=', 1)[1], r[4].split('=', 1)[1]
    sens = 'YES' if SENSITIVE.search(fields) or name in ('users', 'backup_codes', 'user_sessions', 'login_history', 'face_registrations', 'api_keys', 'password_resets') else ''
    idx = idx.replace("'", '').strip('[]') if idx != '-' else '—'
    out.append(f"| `{name}` | {cnt} | {ten} | {sens} | {idx} | {fields.replace(',', ', ') or '—'} |")
open('/app/handoff/DATABASE_COLLECTIONS.md', 'w').write('\n'.join(out) + '\n')
print(len(rows), sum(1 for l in out if '| YES |' in l))

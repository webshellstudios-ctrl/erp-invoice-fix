import json, re, subprocess, collections
d = json.load(open('/app/handoff/openapi.json'))
schemas = d.get('components', {}).get('schemas', {})

# map function name -> file:line
idx = {}
out = subprocess.run(r"grep -rnE '^\s*(async )?def [a-zA-Z0-9_]+' /app/backend --include=*.py", shell=True, capture_output=True, text=True).stdout
for line in out.splitlines():
    m = re.match(r'(/app/backend/[^:]+):(\d+):\s*(?:async )?def ([A-Za-z0-9_]+)', line)
    if m and 'backup' not in m.group(1) and '/tests/' not in m.group(1):
        idx.setdefault(m.group(3), []).append(f"{m.group(1).replace('/app/','')}:{m.group(2)}")

def fields(ref):
    name = ref.split('/')[-1]
    s = schemas.get(name, {})
    props = s.get('properties', {})
    req = set(s.get('required', []))
    return name, [f"{k}{'*' if k in req else ''}" for k in props]

def body_desc(op):
    rb = op.get('requestBody')
    if not rb:
        return ''
    for ct, c in rb.get('content', {}).items():
        sch = c.get('schema', {})
        if '$ref' in sch:
            n, f = fields(sch['$ref'])
            return f"{n}: {', '.join(f[:12])}{' …' if len(f) > 12 else ''}"
        if ct.startswith('multipart'):
            return 'multipart/form-data (file upload)'
        return sch.get('type', ct)
    return ''

def resp_desc(op):
    r = op.get('responses', {}).get('200', {})
    for c in r.get('content', {}).values():
        sch = c.get('schema', {})
        if '$ref' in sch:
            return sch['$ref'].split('/')[-1]
        if sch.get('type') == 'array' and '$ref' in sch.get('items', {}):
            return 'list[' + sch['items']['$ref'].split('/')[-1] + ']'
    return 'JSON (untyped dict/list)'

groups = collections.OrderedDict()
auth_ct = collections.Counter()
for path, ops in sorted(d['paths'].items()):
    for meth, op in ops.items():
        if meth not in ('get', 'post', 'put', 'patch', 'delete'):
            continue
        fn = re.sub(r'_api_.*$', '', op.get('operationId', ''))
        fn = re.sub(r'_(get|post|put|patch|delete)$', '', fn)
        loc = idx.get(fn, ['unknown'])
        params = [p['name'] + ('*' if p.get('required') else '') for p in op.get('parameters', []) if p.get('in') == 'query']
        hdr = [p['name'] for p in op.get('parameters', []) if p.get('in') == 'header']
        if op.get('security'):
            auth = 'Bearer'
        elif any(h.lower() == 'authorization' for h in hdr):
            auth = 'Authorization header'
        else:
            auth = 'None declared'
        auth_ct[auth] += 1
        g = '/'.join(path.split('/')[:3])
        groups.setdefault(g, []).append((meth.upper(), path, fn, auth, ', '.join(params), body_desc(op), resp_desc(op), loc[0] + (f' (+{len(loc)-1} defs)' if len(loc) > 1 else '')))

lines = ["# API Reference (generated from the running app's route table)", "",
         "Source: `GET http://localhost:8001/openapi.json` captured on the preview pod, 2026-12-14. "
         "Code location is matched by handler function name; where several functions share a name, the first match is shown and `(+N defs)` flags duplicates — confirm in code.", "",
         "Legend: `*` = required. **Auth** = what FastAPI declares. `Bearer` means the route depends on an HTTPBearer security scheme (JWT). "
         "`None declared` means no auth dependency is visible in the OpenAPI schema — the handler may still check a token manually; **verify before relying on it**.", "",
         f"Totals: {sum(len(v) for v in groups.values())} operations across {len(d['paths'])} paths. Auth breakdown: " + ', '.join(f'{k}: {v}' for k, v in auth_ct.items()), ""]
for g, rows in groups.items():
    lines.append(f"## `{g}` ({len(rows)})")
    lines.append("")
    lines.append("| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for r in rows:
        lines.append('| ' + ' | '.join(x.replace('|', '\\|') if x else '—' for x in r) + ' |')
    lines.append("")
open('/app/handoff/API_REFERENCE.md', 'w').write('\n'.join(lines))
print(auth_ct, len(lines))
nodecl = [(r[0], r[1]) for rows in groups.values() for r in rows if r[3] == 'None declared']
print(len(nodecl))
print([p for m, p in nodecl if any(k in p for k in ('superadmin', 'users', 'backup', 'employees', 'export', 'rbac', 'customers', 'settings'))][:60])

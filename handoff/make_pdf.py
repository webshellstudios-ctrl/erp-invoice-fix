import markdown, subprocess, sys, pathlib
css = """body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5px;line-height:1.45;margin:0;color:#111}
h1{font-size:20px;border-bottom:2px solid #333;padding-bottom:4px}h2{font-size:15px;margin-top:22px;border-bottom:1px solid #aaa;page-break-after:avoid}
h3{font-size:12.5px;page-break-after:avoid}table{border-collapse:collapse;width:100%;margin:6px 0;font-size:9px;page-break-inside:auto}
td,th{border:1px solid #bbb;padding:3px 4px;vertical-align:top;word-break:break-word}th{background:#eee}tr{page-break-inside:avoid}
code{background:#f3f3f3;padding:0 2px;font-size:9px;word-break:break-all}pre{background:#f6f6f6;padding:6px;white-space:pre-wrap;font-size:8.5px;border:1px solid #ddd}
@page{size:A4;margin:14mm 12mm}"""
for name in sys.argv[1:]:
    src = pathlib.Path(f'/app/handoff/{name}.md')
    html = markdown.markdown(src.read_text(), extensions=['tables', 'fenced_code', 'toc'])
    note = '<p><em>Note: Mermaid diagrams are shown as source text in this PDF; render them in GitHub or mermaid.live.</em></p>' if 'mermaid' in src.read_text() else ''
    out = pathlib.Path(f'/app/handoff/{name}.html')
    out.write_text(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{note}{html}</body></html>')
    subprocess.run(['chromium', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf=/app/handoff/{name}.pdf', str(out)], check=True, capture_output=True, timeout=200)
    out.unlink()
    print(name, 'ok')

import html, re

src = open('../privacy-policy-draft.md').read()
# Cut the draft header block (title + notes + --- separator) — not part of published text
src = src.split('\n---\n', 1)[1].lstrip('\n')
src = src.replace('Effective date: __________ (set on publication)', 'Effective date: December 10, 2026')

lines = src.split('\n')
out = []
in_list = False
for ln in lines:
    if ln.startswith('- '):
        if not in_list:
            out.append('<ul>'); in_list = True
        item = ln[2:]
        item = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(item))
        out.append(f'<li>{item}</li>')
        continue
    if in_list:
        out.append('</ul>'); in_list = False
    if ln.startswith('# '):
        out.append(f'<h1>{html.escape(ln[2:])}</h1>')
    elif ln.startswith('## '):
        out.append(f'<h2>{html.escape(ln[3:])}</h2>')
    elif ln.strip() == '':
        continue
    else:
        out.append(f'<p>{html.escape(ln)}</p>')
if in_list: out.append('</ul>')
body = '\n'.join(out)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Client Progress Tracker — Privacy Policy</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
         max-width: 720px; margin: 2rem auto; padding: 0 1rem; line-height: 1.6; color: #1c1c1e; }}
  h1 {{ font-size: 1.6rem; }} h2 {{ font-size: 1.2rem; margin-top: 1.8rem; }}
  li {{ margin: 0.4rem 0; }}
</style>
</head>
<body>
{body}
</body>
</html>
'''
open('index.html','w').write(page)
print('wrote index.html,', len(page), 'bytes')

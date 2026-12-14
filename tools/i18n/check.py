import sys, json, subprocess, re, os
f = sys.argv[1]
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'extract.py'), f, os.environ.get('TEMP','.') + '/chk.json'], capture_output=True)
for s in json.load(open(os.environ.get('TEMP','.') + '/chk.json', encoding='utf-8')):
    if re.search(r'[ãõçáéíóúâêô]|\b(?:não|de|da|do|em|e|o|a|os|as|um|uma|com|para|que|no|na)\b', s) and not s.startswith(('http','<rect','stroke')):
        print('-', s[:200])

"""Monta a pagina HTML do weekly a partir do corpo (body) escrito pelo Claude.

Uso:  python -I scripts/build.py <body.html> <saida.html> "Weekly BR1 Guia DD/MM-DD/MM"
assets/head.html tem o CSS (azul, IBM Plex) e abre <body>; assets/tail.html tem o script do botao
"Copiar relatorio" (usa #copiar, #alvo e #status). O body comeca em <div class="wrap"> e termina
com o </div> que fecha o wrap.
"""
import os
import sys

aqui = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(os.path.dirname(aqui), 'assets')
body_path, out_path, titulo = sys.argv[1], sys.argv[2], sys.argv[3]
head = open(os.path.join(assets, 'head.html'), encoding='utf-8').read()
tail = open(os.path.join(assets, 'tail.html'), encoding='utf-8').read()
body = open(body_path, encoding='utf-8').read()
import re
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % titulo, head, count=1)
doc = head.rstrip('\n') + '\n\n' + body + '\n' + tail + '\n</body>\n</html>\n'
assert doc.startswith('<!DOCTYPE html>'), 'head.html deve comecar com <!DOCTYPE html>'
open(out_path, 'w', encoding='utf-8').write(doc)
print('ok', len(doc), out_path)

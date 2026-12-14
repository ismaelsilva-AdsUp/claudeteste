"""Monta a pagina HTML do relatorio a partir do corpo (body) escrito pelo Claude.

Uso:  python -I scripts/build.py <body.html> <saida.html> "OGC 14/12 por Source"
Le assets/head.html e assets/tail.html (CSS e script do botao Copiar relatorio).
O body deve comecar em <div class="wrap"> e conter #relatorio, #copiar-tudo,
#copiar-tabela (oculto) e #status. O arquivo final comeca com <!DOCTYPE html>.
"""
import os
import sys

aqui = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(os.path.dirname(aqui), 'assets')
body_path, out_path, titulo = sys.argv[1], sys.argv[2], sys.argv[3]

head = open(os.path.join(assets, 'head.html'), encoding='utf-8').read()
tail = open(os.path.join(assets, 'tail.html'), encoding='utf-8').read()
body = open(body_path, encoding='utf-8').read()
head = head.replace('OGC 16/10 vs Metas', titulo)

doc = ('<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
       + head + '\n</head>\n<body>\n' + body + tail + '\n</body>\n</html>\n')
open(out_path, 'w', encoding='utf-8').write(doc)
print('ok', len(doc), out_path)

# Como subir esta skill para o Claude no navegador

Esta pasta é uma skill do Claude (`relatorio-ogc-por-source`). Ela tem as regras de formato, as metas, o roteiro de cálculo e o modelo de página do relatório diário do OGC.

## Estrutura

```
relatorio-ogc-por-source/
  SKILL.md                      instruções principais (o Claude lê este primeiro)
  README.md                     este arquivo (pode ficar de fora do repositório)
  references/
    dados.md                    onde buscar cada dado (GAM, Mesh, Pricing, Slack, Granola)
    formato.md                  estrutura exata do bloco copiável
    hub-roas.md                 área de Metas de ROAS e a conta do ROAS necessário
  scripts/
    calc.py                     calcula tudo a partir de data/historico.json
    build.py                    monta o HTML final (CSS + corpo + script do botão)
  assets/
    head.html  tail.html        CSS e script do botão "Copiar relatório"
    body-modelo-17-12.html      corpo do relatório enxuto de 17/12, para copiar
  data/
    historico.json              dados diários de 04/12 a 13/12
```

## Opção A: no repositório da sessão (recomendado)

1. Confirme que o repositório é **privado** (GitHub, Settings, General, Danger Zone). A skill tem metas e regras internas.
2. Copie a pasta inteira para `.claude/skills/relatorio-ogc-por-source/` do repositório (`ismaelsilva-AdsUp/claudeteste`).
3. Faça commit e push. Uma sessão nova do Claude Code no navegador sobre esse repositório já enxerga a skill.
4. Na sessão, peça "gere o relatório de hoje" e anexe os dois CSVs do Hub.

Pelo terminal, a partir da pasta do repositório clonado:

```powershell
Copy-Item -Recurse "C:\Users\NotebookIncred\Desktop\AdsUp\relatorio-ogc-por-source" ".claude\skills\relatorio-ogc-por-source"
git add .claude/skills/relatorio-ogc-por-source
git commit -m "Adiciona skill do relatório diário do OGC por source"
git push
```

## Opção B: skill pessoal da conta

No claude.ai, em Configurações, Capacidades (Skills), envie a pasta zipada com `SKILL.md` na raiz do zip. Fica disponível em todo lugar, mas a sessão de código na nuvem só enxerga se o ambiente a carregar.

## O que a sessão do navegador não tem

- **Memória local.** Tudo o que importa está no `SKILL.md` e nas referências.
- **Pasta Downloads.** Anexe os CSVs do Hub na conversa.
- **Pasta de trabalho.** Os scripts rodam dentro da pasta da skill, sem depender de caminho local.
- **Conectores.** Precisam estar ligados na sessão (GAM, Mesh, Slack, Granola, ClickUp, Pricing, artefatos). Na tela "Ambiente" aparecem os conectados.

## Manutenção

- Ao fechar o relatório do dia, acrescente o dia novo ao `data/historico.json` (formato na chave `_nota`) para o próximo `calc.py` ter o dia anterior.
- Quando as metas de RPMS ou de ROAS mudarem, edite `SKILL.md` e o dicionário `T` de `scripts/calc.py`.
- Para um dia novo, o corpo anterior (`assets/body-modelo-*.html`) é o melhor ponto de partida.

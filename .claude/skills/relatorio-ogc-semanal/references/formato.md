# Formato do weekly (modelo "📄 Modelo de Report" do ClickUp)

O corpo do weekly de 03/12 a 09/12 está em `assets/body-modelo-03-09-12.html`: copie e troque datas, números e textos. Mantenha as classes e ids (`.wrap`, `h1.pg`, `p.sub`, `.check`, `.bar`, `#copiar`, `#status`, `.box#alvo`, `table` com `td.n` nas colunas numéricas e `td.c` no farol, `p.legend`, `.foot`, `span.ok`, `span.fill`), porque o CSS e o script do botão dependem deles.

## Ordem da página

1. `h1.pg` "Weekly BR1 · DD/MM a DD/MM" e `p.sub` (sete dias fechados, comparado com os sete anteriores, fato novo do período, por exemplo "primeira semana inteira com as metas de dezembro").
2. `.check`: "Conferência feita antes de entregar", uma linha por conferência, com `Bate`, `Atenção` ou `Não conferido na tela`.
3. `.bar`: botão "Copiar relatório" e `#status`.
4. `.box#alvo` (o que vai para o ClickUp):
   - `h1` "Weekly ( @Marcillio · @Jader Peterson · @Terry Damasio )";
   - `Squad: ADSUP - BR1 (O Guia do Crédito) · Período: DD/MM a DD/MM (7 dias fechados), comparado com DD/MM a DD/MM`;
   - `h2` "1. Resultado x meta (DD/MM a DD/MM)", tabela e `p.legend`;
   - `h2` "2. 🔴 Fora da meta: causa raiz e plano da semana";
   - `h2` "3. 🟢 Dentro da meta: o que está funcionando";
   - `h2` "4. ✅ Status dos planos de ação da semana passada";
   - `h2` "5. 🚧 Preciso de".
5. `.foot`: "Como cada número foi calculado".

## Tabela

`Source | RPMS | Meta | EPC/RPA | Meta | Farol`. Linhas, nesta ordem: meta, rcs, pushalert, welcomedrip, wpp, everinbox.
- Coluna EPC/RPA: na `meta`, `RPA $0,1849` contra $0,17; em rcs, pushalert, welcomedrip e wpp, `EPC $x`; `sem leitura` no pushalert quando o EPC não for confiável; `—` quando não há EPC.
- Farol: dois emojis, 1º RPMS e 2º EPC/RPA (⬜ sem meta ou sem leitura). Asterisco na meta de EPC quando for a de novembro.
- Legenda: "Farol: 1º emoji = RPMS · 2º = EPC/RPA. 🟢 dentro da meta · 🟡 até 10% abaixo · 🔴 mais de 10% abaixo · ⬜ sem meta ou sem leitura." mais a origem das metas e o atingimento ponderado das seis sources com a comparação da semana anterior.

## Seção 2 (fora da meta)

- Título de cada bloco: `<h3>source 🔴 (RPMS $41,74 vs meta $50, 83%)</h3>`, e `· EPC 🔴 ($0,0801 vs $0,10)` quando o EPC também está fora.
- SITE sempre primeiro, com o farol do site (RPMS contra $120): **Leitura**, **Aquisição** (RPA, custo médio por dia, ROAS, melhores e piores dias) e **ROAS do mês (Hub)**.
- Cada source: **Causa raiz** (o que mudou nos números: RPMS, eCPM, impressão por sessão, MR, sessões; e o que veio do contexto, citando a fonte e a data), **EPC** quando houver, **Plano da semana** (ação concreta, com o responsável e o id da task entre colchetes se existir).
- Causa raiz não é hipótese solta: cite o dado que a sustenta. Onde for hipótese, diga que é.

## Seção 3 (dentro da meta)

`<li><strong>meta (RPMS $166,94, 104% da meta, +0,6%):</strong> leitura. <ul><li><strong>Atenção:</strong> o que pode quebrar</li></ul></li>`

## Seção 4 (status dos planos)

Um `li` por plano da semana anterior: `<strong>source: plano:</strong> feito / não feito / interrompido / [confirmar] / [pendente]`, com o número que prova.

## Seção 5 (Preciso de)

`<strong>Pessoa:</strong> pedido objetivo e para quê.`

## Estilo

- Português do Brasil, direto. Valores em US$ com vírgula decimal e ponto de milhar ($23.432,21). Variações com sinal (+3,5%).
- Dados medidos, deduções ("conta minha") e hipóteses são coisas diferentes e aparecem como tal.
- Sem anunciantes e sem Top 10.
- A explicação de método fica no `.foot` e na caixa `.check`, não dentro de `#alvo`.

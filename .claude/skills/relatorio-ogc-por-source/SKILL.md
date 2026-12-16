---
name: relatorio-ogc-por-source
description: Gera o relatório diário de monetização do oguiadocredito.com (OGC, squad ADSUP BR1) source por source, comparado às metas de RPMS, com a área de Metas de ROAS do Hub, e publica como página HTML privada com bloco copiável para o ClickUp. Acione quando o Ismael pedir "gere o relatório de hoje", "relatório do OGC", "relatório por source", "relatório de sexta, sábado e domingo", ou o monitoramento diário de RPMS por source do oguiadocredito.com. Responda em PT-BR.
---

# Relatório diário do OGC por source

Produz, para o Ismael (AdOps, AdsUp/Grid Mídia), o relatório do dia anterior fechado (ou de vários dias fechados, às segundas: sexta, sábado e domingo) do **oguiadocredito.com**, source por source, contra as metas de RPMS. A saída é uma página HTML privada (artefato) com um botão que copia o relatório para o ClickUp.

Quando ele pedir "o relatório de hoje", é o dia anterior fechado. Nunca use o dia corrente (parcial) para farol.

## Antes de escrever, junte os insumos

1. **Dados** (ver [references/dados.md](references/dados.md)): GAM direto (receita, impressões, requisições, match rate por source e por bloco), Mesh (session_starts e sessões únicas por source), rebid por unidade de anúncio, receita e sessões de todas as sources do site.
2. **CSVs do Hub.** O Ismael coloca na pasta Downloads (ou anexa na conversa) dois arquivos por dia: `acompanhamento-diario-performance-global-<data>.csv` e `metas-mensais-performance-global-<mês>.csv`. Eles alimentam a área "Metas de ROAS". Se não vierem, peça. O conector do Hub nem sempre dá acesso.
3. **Causas.** Leia Granola (daily do dia), Slack (#adsup-daily, #adsup-aquisicao, #adsup-retencao, #adsup-aquisição-alertas com o bot de ROAS) e ClickUp quando ajudar. Leia também o histórico do Pricing (somente leitura) para listar mudanças de piso no período. Marque como hipótese tudo o que não estiver provado, e diga "não achei ação" em vez de inventar.
4. **Cálculos:** `python -I scripts/calc.py 11/12,12/12,13/12` lê `data/historico.json` (que tem 04/12 a 13/12) e imprime tudo o que o relatório cita: receita e variações, RPMS e % da meta, método de sessões únicas, ponderado, janela de 7 dias, rebid e séries. Acrescente os dias novos ao `historico.json` (formato descrito na chave `_nota`) antes de rodar. O dia anterior ao primeiro dia do relatório também precisa estar no arquivo.

## Definições (não mude sem o Ismael pedir)

- **RPMS** = receita do GAM ÷ `session_starts` × 1000, da view `vw_fact_content_metrics_by_domain_channel_source` do Mesh com `domain` e `site` = oguiadocredito.com. É o método do Hub. Sessões únicas dão RPMS menor; vão só no rodapé "Conferência".
- **Metas de RPMS (dezembro/2026, Marcillio 03/12):** projeto $120, meta $160, rcs $230 (source `adsup_br1_rcs`), welcomedrip $105, pushalert $50, wpp $90, everinbox $65. A source `sms` fica de fora. Em novembro eram outras. Quando o mês virar, confirme as metas novas com o Marcillio (DM) ou em `metas_squad_ver` antes do relatório.
- **Farol:** 🟢 ≥100% da meta, 🟡 80–99,9%, 🔴 <80%. Só farol de RPMS, não há meta de eCPM.
- **RPMS do projeto** = receita do site ÷ todas as sessões do site (todas as sources).
- **Atingimento ponderado** = soma da receita real das seis sources ÷ soma de (meta × session_starts ÷ 1000) das seis.
- **GAM por source:** agregue pela dimensão `CHANNEL` filtrando `utm_source=` (a CHANNEL é multivalorada e soma 200x se não filtrar). Nunca quebre por URL, a menos que peçam. MR é ponderado por requisição, nunca média simples.
- **Rede:** o OGC fica na rede FDR | GRIDMIDIA (22002220734). O chat1.oguiadocredito.com fica na rede do Radar e não entra.
- **Mesh:** `agg_analytics_hourly.ts` é UTC (BRT = UTC−3). Para o dia BRT use a janela 03:00 UTC a 03:00 UTC do dia seguinte.
- **Rebid:** unidades `as_oguiadocredito_mob_offerwall_<source>-rb-1..6` e `..._top_rec_<source>-rb-1..6`. Calcule receita do rebid, fatia da receita e das requisições da meta, "RPMS sem rebid" e confira que o eCPM desce da faixa 1 para a 6.
- **wpp:** disparo = horas com mais de 800 sessões únicas (Mesh, hora BRT). Sem pico, o wpp está sem disparo.

## Formato do relatório (regras fixas)

Detalhe e exemplo completo em [references/formato.md](references/formato.md); o corpo do último relatório está em `assets/body-modelo-14-12.html` e é o modelo a copiar.

- Título: `[MONETIZAÇÃO · POR SOURCE] · [ADSUP BR1] · [DD/MM] 🔴/🟡/🟢`.
- Linhas de abertura: Site e Dados de, **RPMS do projeto**, **Atingimento ponderado**, comparativo com o fim de semana anterior (quando aplicável) e **Rebid**.
- Um bloco por source, nesta ordem: meta, wpp, rcs, welcomedrip, pushalert, everinbox (everinbox é source normal, meta $65). Título `🔴 META · meta de RPMS $160`, onde o farol é o do período junto.
- Dentro do bloco: **O que aconteceu** como lista aninhada com **uma linha por dia** (Sexta 11/12, Sábado 12/12…) mais uma linha "Três dias" (ou "Dia"); cada linha traz farol, RPMS e % da meta, receita e variação, impressões e variação, eCPM e variação, match rate. Na meta, **Por bloco** também em lista, uma linha por bloco (offerwall sem rebid, top_rec, interstitial), com os dias lado a lado.
- Depois: **Causa** e **Ação** para source fora da meta; **Atenção** para source verde.
- **Toda source 🔴 (e 🟡) leva causa e ação no comentário, sem exceção.** Antes de publicar, confira as cinco linhas uma a uma.
  - **Causa:** o que foi medido ou documentado vem primeiro (dado do GAM/Mesh/Hub, daily, Slack, Pricing), com a fonte e a data. Se só houver hipótese, escreva a melhor hipótese sustentada pelos números, diga o que a sustenta e o que falta para confirmar. Não deixe "não medi" como única frase de causa.
  - **Ação:** um passo concreto, com dono (quem faz) e prazo (hoje, amanhã, antes da daily), dentro do que o AdOps controla: qual piso ou bloco olhar, qual dado cruzar, quem cobrar e o quê. "Conferir", "acompanhar" ou "vale o diagnóstico" sozinhos não valem. Nunca proponha aplicar mudança de piso por conta própria; proponha o que o Ismael decide.
  - Diga "não achei ação" só depois de procurar, e escreva onde procurou.
- **Não colocar:** anunciantes e Top 10, "O que fiz", "Resumo", "(era X)", sessões ou métricas por sessão no texto (só no rodapé), bloco do creditou, e a explicação do farol dentro do bloco copiável (ela vai no rodapé da página).
- Manter variações percentuais de receita, o parágrafo "Rebid:" e a linha "Atingimento ponderado".
- Área **[METAS DE ROAS · SQUAD BR 1]** (ver [references/hub-roas.md](references/hub-roas.md)).
- **Ressalvas** curtas e específicas, e a linha final `cc: @Jader Peterson @Terry Damasio @Marcillio - AdOps Pleno InCred`.
- Rodapé da página: "Como ler o farol", "De onde vêm os números", "Conferência" (com o que mudaria de farol pelo método de sessões únicas).

## Montar e publicar

1. Escreva o corpo em `body-DDMM.html`, copiando a estrutura de `assets/body-modelo-14-12.html` (div `.wrap`, header, `.panel` com `#relatorio`, `#status`, footer). Mantenha `#copiar-tudo` e o `#copiar-tabela` oculto, porque o script do botão depende deles.
2. `python -I scripts/build.py body-DDMM.html painel-ogc-DDMM.html "OGC DD/MM por Source"` junta `assets/head.html` (CSS) + corpo + `assets/tail.html` (script do botão) e grava um arquivo que começa com `<!DOCTYPE html>`.
3. Antes do primeiro publish da sessão, leia o guia de artefatos (`guide`, tópico `pages`). Publique com `publish_files` (`as: "index.html"`, ícone `chart`, título "OGC DD/MM por Source"). Cada relatório é um artefato novo, com link novo. Nunca peça para alterar compartilhamento; artefatos nascem privados.
4. Responda com o link, um resumo curto do que fechou e as ressalvas (o que é dedução sua e o que não foi verificado).

## Conferência antes de publicar

- Receita por source no GAM bate com a view do Mesh (até $0,02).
- As seis sources somam ~99,5% da receita do site (o resto é `sms`).
- O eCPM das faixas de rebid desce da 1 para a 6.
- Afirmações do tipo "menor desde", "maior" e contagens de dias acima da meta conferidas contra a série que o `calc.py` imprime.
- Todo número derivado (ROAS necessário, custo de RCS) marcado como "conta minha".

## Regras de conduta

- Só confirme ações no ClickUp (criar tarefas) com o Ismael antes. Não poste no Slack sem perguntar.
- O Pricing é somente leitura aqui: nunca aplique mudança por conta própria.
- Não salve conteúdo de reunião em memória sem pedido.
- Não repita nome, e-mail ou dados pessoais em chamadas a serviços externos.

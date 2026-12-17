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

Detalhe e exemplo completo em [references/formato.md](references/formato.md); o corpo do último relatório aprovado pelo Ismael está em `assets/body-modelo-17-12.html` e é o modelo a copiar. **Este é o formato enxuto que ele quer; não acrescente de volta o que ele cortou.**

- Título: `[MONETIZAÇÃO · POR SOURCE] · [ADSUP BR1] · [DD/MM] 🔴/🟡/🟢`, depois só a linha **Site** e **Dados de** (sem a lista de metas, sem RPMS do projeto, sem atingimento ponderado, sem comparativo de fim de semana ou de quarta anterior, sem parágrafo de Rebid dentro do bloco copiável).
- Um bloco por source, nesta ordem: meta, wpp, rcs, welcomedrip, pushalert, everinbox (everinbox é source normal, meta $65). Título `🔴 META · meta de RPMS $160`.
- Dentro do bloco, três itens, nesta ordem:
  - **O que aconteceu:** lista aninhada. Em todas as sources, a linha do dia (farol, RPMS e % da meta, receita e variação, impressões e variação, eCPM e variação, match rate com o dia anterior entre parênteses, sessões e variação). **Só a meta** leva também "Contra a mesma semana anterior" (receita e eCPM, quanto da receita do site e quanto abaixo da meta de RPMS) e "Sete dias" (RPMS e % da meta). Sem "Por bloco".
  - **Causa** e **Ação**, resumidas (regras abaixo).
- **Toda source 🔴 (e 🟡) leva Causa e Ação, em linhas separadas, sem exceção.** Source 🟢 leva **Atenção**. Antes de publicar, confira as seis linhas uma a uma.
  - **Causa (cerca de 300 a 430 caracteres, 2 a 4 frases curtas):** o que foi medido ou documentado vem primeiro (GAM, Mesh, Hub, daily, Slack, Pricing), só com o número que explica. Se só houver hipótese, escreva "Hipótese:" e diga em poucas palavras o que falta para confirmar. Leitura própria vai marcada como "leitura minha". Sem narrar a thread do Slack, sem listar todas as trocas de piso, sem repetir o que a linha do dia já mostra.
  - **Ação (cerca de 150 a 290 caracteres, 1 ou 2 passos):** dono, prazo (hoje, antes do disparo, na daily 09:30, até amanhã) e o que fazer: qual dado cruzar, quem cobrar e o quê, o que decidir. "Conferir", "acompanhar" ou "vale o diagnóstico" sozinhos não valem. Nunca proponha aplicar mudança de piso por conta própria; proponha o que o Ismael decide. Não escreva "não aplico nenhuma mudança".
  - Diga "não achei ação" só depois de procurar, e escreva onde procurou.
- **Não colocar no bloco copiável:** anunciantes e Top 10, "O que fiz", "Resumo", "(era X)", métricas por sessão além das sessões da linha do dia, bloco do creditou, explicação do farol, **Ressalvas**, "Por bloco", "Outros" da área de ROAS, "Nota sobre as metas", "Leitura" e o ROAS necessário. Tudo isso que for útil vai no **rodapé da página** (parágrafos "Fora do bloco copiável" e "Ressalvas").
- Área **[METAS DE ROAS · SQUAD BR 1]** (ver [references/hub-roas.md](references/hub-roas.md)): título com farol do global do dia, linha **Dados de**, uma linha por canal (Global, Aquisição, Email, Push, WhatsApp, RCS) e, só para a aquisição quando estiver fora da meta, **Causa (aquisição)** e **Ação (aquisição)** no mesmo tamanho resumido. Os cálculos do ROAS necessário seguem no rodapé.
- Linha final `cc: @Jader Peterson @Terry Damasio @Marcillio - AdOps Pleno InCred`.
- Rodapé da página: "Como ler o farol", "De onde vêm os números", "Fora do bloco copiável", "Ressalvas", "Sessões" e "Conferência" (com o que mudaria de farol pelo método de sessões únicas).

## Montar e publicar

1. Escreva o corpo em `body-DDMM.html`, copiando a estrutura de `assets/body-modelo-17-12.html` (div `.wrap`, header, `.panel` com `#relatorio`, `#status`, footer). Mantenha `#copiar-tudo` e o `#copiar-tabela` oculto, porque o script do botão depende deles.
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

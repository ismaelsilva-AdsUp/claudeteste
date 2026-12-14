# Onde buscar cada dado do weekly

Use as skills `incred-gam`, `incred-mesh` e `incred-pricing` para a sintaxe das ferramentas.

## GAM por source (conector Frontier GAM, rede FDR 22002220734)

- Período dos 7 dias e, separadamente, dos 7 anteriores. Por source (dimensão `CHANNEL` com `CHANNEL CONTAINS utm_source=`), sem URL.
- Métricas: `AD_EXCHANGE_TOTAL_REQUESTS`, `AD_EXCHANGE_IMPRESSIONS`, `AD_EXCHANGE_REVENUE`, `AD_EXCHANGE_AVERAGE_ECPM`, `AD_EXCHANGE_MATCH_RATE`.
- Sources: `meta`, `adsup_br1_rcs` (rcs), `pushalert`, `welcomedrip`, `wpp`, `everinbox`, `sms`.
- Total do site por dia em consulta separada (sem `CHANNEL`). Receita, requisições e MR por dia.
- Se o conector principal der 429, use o conector GAM do plugin (`plugin_incred-gam_frontier-gam`). Evite chamadas GAM em paralelo.

## Mesh: sessões e RPA

Sessões por source e por dia (método do Hub, `session_starts`):

```sql
SELECT dt, channel_source, sum(session_starts) AS starts, round(sum(revenue),2) AS receita
FROM vw_fact_content_metrics_by_domain_channel_source
WHERE dt >= 'X' AND dt <= 'Y' AND domain = 'oguiadocredito.com' AND site = 'oguiadocredito.com'
  AND channel_source IN ('meta','wpp','adsup_br1_rcs','welcomedrip','pushalert','sms','everinbox')
GROUP BY dt, channel_source ORDER BY channel_source, dt
```

Total do site: a mesma consulta sem o filtro de `channel_source`, com `GROUP BY dt`.

RPA e ROAS da Aquisição:

```sql
SELECT dt, round(sum(gam_revenue),2) AS receita, sum(ads_conversions) AS conv, round(sum(ads_cost),2) AS custo
FROM vw_fact_performance_metrics_by_domain_campaign
WHERE dt >= 'X' AND dt <= 'Y' AND domain = 'oguiadocredito.com'
GROUP BY dt ORDER BY dt
```

Essa visão inclui o chat1.

## EPC pela régua do Hub (razão das somas)

- **RCS:** `incred.vw_fact_rcs_daily` com `site_destino='oguiadocredito.com'`; `receita ÷ cliques_totais`. A receita bate com o GAM `utm_source=adsup_br1_rcs` ao centavo. Os cliques batem com o encurtador (`console_shortener_clicks_daily`, `is_bot=false`, destino OGC, src adsup_br1_rcs) com diferença de 2.
- **welcomedrip:** `vw_fact_ev_pushalert_drip_daily`, `click_count` das automações `1f1c2603-fc65-6ed0-95bc-ebd03e106f31` [PUSH-ADSUP-WD-EP-FIN-BR1] (cerca de 87% dos cliques) e `7eb80332-9dc8-4156-99af-39dbb27652f0` [PUSH-ADSUP-WD-OGC-BR1]. Confirmação pela receita em `gam_report_utms FINAL` com `custom_criteria LIKE 'utm_campaign=undefined_<id>%'` na rede 22002220734 (bate com a source a menos de $0,15).
- **pushalert:** `vw_fact_ev_pushalert_daily_metrics`, origem Pushalert, projetos `BR META ADS` e `brH1`. **Não confiável:** sai cerca de 4 sessões por clique, contra menos de 1 nos outros canais, então o EPC sai inflado. O time de Dados foi acionado para conferir. Marque o EPC do push como "sem leitura" até a resposta.
- **wpp:** receita da source ÷ cliques humanos do encurtador com destino OGC (src=wpp), cliques totais (desde 26/11 o Hub deixou de usar cliques únicos; não compare com números anteriores).
- Definições oficiais: ferramentas `glossario_buscar` e `glossario_indicador` do conector Hub (RCS `rcs-epc`, Push `push-epc`, Welcome Drip `push-epc-automacao`, WhatsApp Inbox `whatsapp-inbox-epc`).
- O Hub (hub.incredhq.com) pede login do Ismael.

## Metas

- Metas de RPMS, EPC e RPA do Squad "BR 1" (AdsUp): ferramenta `metas_squad_ver` e `metas_squad_historico` do conector Hub. Conferir o mês.
- ROAS do mês (Hub): vem dos CSVs `metas-mensais-performance-global-*.csv` que o Ismael deixa em Downloads (global, aquisição, e-mail, push, INBOX = WhatsApp, RCS). Se não vierem, cite os números da manhã do diário.

## Contexto qualitativo

- Diários do Ismael: comentários da task ClickUp **86bbrjpdn** ("Report Diário - Squad Adsup BR1"). O resultado costuma passar do limite e vai para arquivo; leia com `python -I` e `sys.stdout.reconfigure(encoding='utf-8')`.
- Slack: #adsup-daily (C0BHFKZ7DJP), #adsup-monetização (C0B4TNXRZHB), #adsup-retenção (C0B7SL4TS1F), #adsup-aquisicao (C0B2H3B58KB). O `oldest` do Slack precisa ser de 2026 (por exemplo, 2026-11-06 03:00 UTC = 1793934000).
- Granola: dailies da semana.
- Tasks de plano já existentes aparecem entre colchetes no corpo (por exemplo [86bd55nzn]). Task nova só com o ok do Ismael.

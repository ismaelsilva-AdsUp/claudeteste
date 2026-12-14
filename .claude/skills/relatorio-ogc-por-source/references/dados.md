# Onde buscar cada dado

Use as skills `incred-gam`, `incred-mesh` e `incred-pricing` para a sintaxe das ferramentas. Aqui está só o que é específico deste relatório.

## GAM (conector Frontier GAM, rede FDR | GRIDMIDIA)

- Relatório personalizado por dia, filtrando o site oguiadocredito.com (rede 22002220734), dimensão `CHANNEL` com filtro `CHANNEL CONTAINS "utm_source="`, sem `URL`.
- Métricas: receita, impressões, requisições (`AD_REQUESTS`/`TOTAL_REQUESTS`), match rate. Calcule eCPM = receita ÷ impressões × 1000. MR do agregado = soma(MR × requisição) ÷ soma(requisição).
- Sources que existem: `meta`, `wpp`, `adsup_br1_rcs` (no relatório: **rcs**), `welcomedrip`, `pushalert`, `everinbox` e `sms` (fora). Somar as seis dá ~99,5% do total do site; o total do site vem de uma consulta sem `CHANNEL`.
- Por bloco da meta: consulta por unidade de anúncio (offerwall, top_rec, interstitial, e as unidades `-rb-1..6` de offerwall e top_rec). O offerwall "sem rebid" é o offerwall base, sem as unidades `-rb`.
- Se o conector principal der 429, use o GAM do plugin (`plugin_incred-gam_frontier-gam`).
- Sites irmãos para a leitura de mercado: guiafinanzzas, financashoje, br.mifinanzzas, credon (crédito) e ocarronovo, minimalguy (outros temas), na mesma rede. Compare o eCPM do dia com o eCPM de referência (por exemplo, quinta contra fim de semana) e diga que a comparação mistura dia útil e fim de semana.

## Mesh (conector Frontier InCred Mesh)

- Sessões por source: `vw_fact_content_metrics_by_domain_channel_source`, com `domain` e `site` = oguiadocredito.com. Use `session_starts` (método do Hub). Sessões únicas (`unique_sessions`) servem só ao "Conferência".
- Sessões de todo o site (para o RPMS do projeto): some todas as sources.
- Conferência de receita: `gam_report_daily_domain_channel_source` do Mesh contra o GAM.
- Pico de disparo do wpp: `agg_analytics_hourly` (ts em UTC), horas com sessões únicas > 800 na source wpp.
- Plano B quando o GAM cair: tabelas `gam_*` do Mesh.

## Pricing (conector Frontier Pricing, somente leitura)

- `list_activity` do domínio `as_oguiadocredito` no período, para listar mudanças de piso (autor, hora, valor antes e depois). Horário de regra e de histórico pode divergir até 3h. Mudança de preço não prova causa.

## Hub (CSVs)

- Ver [hub-roas.md](hub-roas.md).

## Contexto qualitativo

- Granola: daily do dia (Terry, Jader, Marcillio, André Igor, Ismael).
- Slack: #adsup-daily (C0BHFKZ7DJP), #adsup-aquisicao (C0B2H3B58KB), #adsup-retencao (C0B7SL4TS1F), #adsup-aquisição-alertas (C0BAPUMG6U9, bot de ROAS com custo de envio do RCS BR1). O usuário do Ismael no Slack é U0AMTM76UKB.
- Conhecimento de fundo: wpp sem disparo desde 05/12 (provedor VSS parou; o Terry monta estrutura própria de WhatsApp até 30/12). Confirme no Slack e na daily se isso mudou.

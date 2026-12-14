---
name: relatorio-ogc-semanal
description: Gera o weekly do squad ADSUP BR1 (oguiadocredito.com, O Guia do Crédito) no modelo "Modelo de Report" do ClickUp — tabela de RPMS e EPC/RPA por source contra a meta, causa raiz e plano da semana das sources fora da meta, o que está funcionando, status dos planos da semana anterior e "Preciso de" — e publica como página HTML privada com botão Copiar relatório. Acione quando o Ismael pedir "gere o relatório semanal", "weekly do OGC", "relatório de DD/MM a DD/MM" do oguiadocredito.com, ou o relatório da semana do Guia do Crédito. Não serve para o relatório diário (use relatorio-ogc-por-source). Responda em PT-BR.
---

# Weekly do OGC (squad ADSUP BR1)

Produz, para o Ismael (AdOps, AdsUp/Grid Mídia), o weekly do **oguiadocredito.com**: 7 dias fechados (de quinta a quarta, por exemplo 03/12 a 09/12), comparado com os 7 dias anteriores. Sai como artefato HTML privado com um botão que copia o relatório para o ClickUp, uma caixa de conferência no topo e notas de método no rodapé. Quando o período pedido tiver tamanho diferente do anterior, compare volume e receita por dia.

Para o relatório diário por source, use a skill `relatorio-ogc-por-source`. As metas de RPMS são as mesmas, mas o formato, o período e o farol são diferentes.

## Fluxo

1. **Fechar o período.** Se o pedido for "gere o relatório de DD/MM a DD/MM", use essas datas. Dias fechados em horário de Brasília.
2. **Puxar os dados** (ver [references/dados.md](references/dados.md)): GAM por source, sessões por source e do site no Mesh, RPA/ROAS da Aquisição, EPC pela régua do Hub, e os dados da semana anterior (em `data/semanas.json`).
3. **Ler o contexto**: os diários do Ismael (comentários da task ClickUp 86bbrjpdn), Slack (#adsup-daily, #adsup-monetização, #adsup-retenção, #adsup-aquisicao) e Granola. É daí que saem as causas e o status dos planos. Leia também o "Plano da semana" do weekly anterior (`assets/body-modelo-*.html`) para montar a seção 4.
4. **Calcular**: `python -I scripts/calc_semanal.py 03/12-09/12` imprime tudo para a semana que estiver em `data/semanas.json`. Para uma semana nova, acrescente uma entrada com o mesmo formato (a anterior vira o campo `anterior`).
5. **Conferir** (ver abaixo) antes de escrever.
6. **Escrever o corpo** copiando `assets/body-modelo-03-09-12.html`, e montar: `python -I scripts/build.py body-DDMM.html relatorio-br1-DDMM-DDMM.html "Weekly BR1 Guia DD/MM-DD/MM"`.
7. **Publicar** com `publish_files` (`as: "index.html"`, ícone `report`, título "Weekly BR1 Guia DD/MM-DD/MM"). Antes do primeiro publish da sessão, leia o guia de artefatos (`guide`, tópico `pages`). Responda com o link, o resumo e as ressalvas.

## Definições

- **RPMS** = receita Ad Exchange do GAM ÷ `session_starts` × 1000 (medida do Hub). Sessões de `vw_fact_content_metrics_by_domain_channel_source` com `domain` e `site` = oguiadocredito.com (sem o chat1, que fica na rede do Radar).
- **Metas de RPMS de dezembro/2026** (Marcillio, 03/12): projeto $120, meta $160, rcs `adsup_br1_rcs` $230, welcomedrip $105, pushalert $50, wpp $90, everinbox $65. A source `sms` é só informativa. Em novembro eram meta 160, rcs 210 (cadastrada em `sms`), welcomedrip 85, pushalert 40, wpp 110, site 100. Quando o mês virar, confirme as metas novas no Hub (`metas_squad_ver`, Squad "BR 1" da AdsUp) e com o Marcillio.
- **Farol do weekly:** 🟢 ≥100% da meta, 🟡 de 90% a 99,9% (até 10% abaixo), 🔴 <90% (mais de 10% abaixo), ⬜ sem meta ou sem leitura. **Atenção: é mais exigente que o do diário (🟡 a partir de 80%).** Na tabela, dois faróis por source: o 1º é o RPMS, o 2º é o EPC/RPA.
- **Atingimento ponderado** = receita das seis sources com meta ÷ Σ(meta × sessões ÷ 1000), semana contra semana anterior com as mesmas metas.
- **EPC** = razão das somas (receita ÷ cliques), nunca média de razões diárias; pela régua do Glossário do Hub. Detalhe em [references/dados.md](references/dados.md). Metas de EPC (Hub, novembro, ainda usadas como referência enquanto dezembro não tiver): RCS $0,12, Push Recorrentes $0,07, Welcome Drip $0,10; wpp e everinbox sem meta de EPC. Marque com asterisco quando a meta for a de novembro.
- **RPA** da Aquisição = `gam_revenue` ÷ `ads_conversions` da `vw_fact_performance_metrics_by_domain_campaign` (domain OGC, inclui o chat1); ROAS = receita ÷ `ads_cost`. Meta de RPA: $0,17 em dezembro ($0,16 em novembro). Na linha da source meta, a coluna EPC/RPA mostra o RPA.
- **GAM:** use `AD_EXCHANGE_TOTAL_REQUESTS`, `AD_EXCHANGE_IMPRESSIONS`, `AD_EXCHANGE_REVENUE`, `AD_EXCHANGE_AVERAGE_ECPM`, `AD_EXCHANGE_MATCH_RATE`, com `CHANNEL CONTAINS utm_source=` e `SITE IN oguiadocredito.com` (rede 22002220734). CHANNEL é multivalorada: sem esse filtro a soma infla. MR do agregado é ponderado por requisição.

## Estrutura do relatório (dentro de `#alvo`)

Modelo completo e atual em `assets/body-modelo-03-09-12.html`. Detalhes em [references/formato.md](references/formato.md).

1. Cabeçalho: `Weekly ( @Marcillio · @Jader Peterson · @Terry Damasio )` e a linha Squad (ADSUP - BR1, O Guia do Crédito) · Período, comparado com os 7 dias anteriores.
2. **1. Resultado x meta:** tabela `Source | RPMS | Meta | EPC/RPA | Meta | Farol` (meta, rcs, pushalert, welcomedrip, wpp, everinbox) e a legenda (régua do farol, de onde vêm as metas de EPC, atingimento ponderado com a semana anterior).
3. **2. 🔴 Fora da meta: causa raiz e plano da semana:** primeiro o SITE (leitura da semana, Aquisição, ROAS do mês no Hub), depois cada source fora da meta com **Causa raiz**, **EPC** (quando houver) e **Plano da semana**, com o id da task do ClickUp entre colchetes quando existir.
4. **3. 🟢 Dentro da meta: o que está funcionando:** cada source verde com a leitura e uma linha **Atenção**.
5. **4. ✅ Status dos planos de ação da semana passada:** um item por plano do weekly anterior, com o que aconteceu. O que não puder confirmar fica como `<span class="fill">[confirmar]</span>` ou `[pendente]`. Nunca dê como feito sem evidência.
6. **5. 🚧 Preciso de:** pedidos por pessoa (Emmanuel, Terry, Marcillio, Time de Dados, Gabriel/Tech, Lucas).

Fora do `#alvo`: `.check` no topo ("Conferência feita antes de entregar") e `.foot` no rodapé ("Como cada número foi calculado").

## Conferência (obrigatória, mais de uma vez)

- Receita do site no GAM = Mesh (diferença de centavos). As sources somam o site menos direct e sources sem meta.
- Receita por source, GAM × Mesh.
- RPMS diário contra os diários do Ismael (task 86bbrjpdn) em dias de amostra, a menos de 1%.
- Metas de RPMS contra a DM com o Marcillio e os diários.
- EPC: receita da view do Hub contra o GAM, cliques da view contra o encurtador ou o Mesh.
- Toda afirmação do tipo "maior desde", "melhor semana desde", "segunda semana acima da meta" precisa ser checada contra os weeklies e a série diária. Se não der para checar, não escreva.
- Cada item da caixa de conferência recebe `Bate`, `Atenção` ou `Não conferido na tela`. O Hub pede login do Ismael: não dá para conferir na tela sem ele.

## Regras de conduta

- Nunca atualize páginas ou documentos do ClickUp que o Ismael deu só "para observar". O relatório vai para ele copiar e colar.
- Peça confirmação antes de criar qualquer task no ClickUp. Não poste no Slack sem perguntar.
- Não digite credenciais. O login do Hub é do Ismael.
- Não repita nome ou e-mail do usuário em serviços externos.
- Marque como hipótese tudo o que não estiver provado, e diga o que não foi verificado.
- O Pricing é somente leitura aqui.

## Quando mudar o modelo

Atualize `assets/body-modelo-*.html` com o corpo do último weekly publicado (é de lá que sai o status dos planos da semana seguinte) e acrescente a semana nova ao `data/semanas.json`.

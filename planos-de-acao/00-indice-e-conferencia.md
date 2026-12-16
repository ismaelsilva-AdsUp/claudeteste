# Planos de ação · Recuperação de RPMS por source · oguiadocredito.com (ADSUP BR1) · 16/12/2026

Dono: Ismael. Revisor: Marcillio. Padrão: "Como fazer um Plano de Ação" (ClickUp, v1 de 16/12).
Arquivos: meta.md, rcs.md, wpp.md, pushalert.md, welcomedrip.md, everinbox.md (um por subtask). Postados nas subtasks do ClickUp em 16/12.

## Resumo por source (dias fechados; base 08–10/12 contra 14–15/12; 15/12 contra meta)

| Source | RPMS base → agora | 15/12 vs meta | Fator que explica | Ação | Esperado 21–22/12 |
|---|---|---|---|---|---|
| Meta | $164,6 → $87,8 (-47%) | $90,4 · 57% de $160 | eCPM -$73 (req/sessão -$28; fill +$24) | parar cortes; um dono só na regra; recompor offerwall de $190 a $250 | ≥ $100 |
| RCS | $254,1 → $154,6 (-39%) | $167,8 · 73% de $230 | eCPM -$103 (fill +$7) | parar cortes, subir offerwall +10%/degrau, teto $140 | ≥ $190 |
| Wpp | $92,0 (04/12) → $76,1 (-17%) | $77,8 · 86% de $90 | eCPM -$22 (densidade +$8) | não mexer offerwall; testar top_rec/interstitial | ≥ $80 |
| Pushalert | $43,1 → $22,6 (-48%) | $20,0 · 40% de $50 | eCPM -$20; densidade -$8; fill +$7 | subir offerwall (MR 63% > meta 55%), teto $125 | ≥ $30 |
| Welcomedrip | $94,2 → $57,6 (-39%) | $56,9 · 54% de $105 | eCPM -$27; densidade -$10 | subir offerwall (qui), olhar funil do drip | ≥ $72 |
| Everinbox | $66,2 → $48,4 (-27%) | $51,4 · 79% de $65 | eCPM -$23 (densidade +$7) | subir offerwall (qui), checar mix de segmentos | ≥ $57 |

## O que o dado diz (vale para os cinco)
1. **A queda é de eCPM, em todas as sources.** Match rate/fill não explicam (fill +$7 no RCS e pushalert; MR do offerwall subiu pouco ou caiu). Por isso "reduzir mais a regra de preço" (ação da descrição da task) **não ataca a causa** e é o "erro mais comum" do padrão do time.
2. Quebra em degraus na sexta 11/12 (eCPM das 5 sources junto: -4% até 10h, -10% 10–15h, -19% 15–18h, -30% 18–24h; sábado -33% a -40%). Slack #creditavel-monetização (12/12): Pluxee e Reallizi saíram e Intermedium/BTG pagam menos na rede FDR.
3. Controle de rede (GAM, 09–10/12 contra 14–15/12): minimalguy -19%, ocarronovo -17%, cashurio -25%, financashoje -28%, guiafinanzzas -46%, **OGC -44%**. Parte é mercado; a parte local **não dá para separar do meu corte de piso** com o dado de hoje (nível 3 de evidência).
4. Compradores (Mesh, 5 sources somadas, por dia): AdWords small businesses $427 → $211 (eCPM $52,7 → $32,0); Enova $114 → $24 (impressões -68%); Intermedium $109 → $39; Pluxee $86 → $18 (-75% de impressões); Standard Economics -89% de impressões.
5. Ação das semanas: piso do offerwall cortado -53% a -64% em quatro sources (11–15/12). Resultado: MR do offerwall +1 p.p. (RCS), +8 (pushalert), +7 (welcomedrip), -11 (everinbox); eCPM -38% a -49%. O corte comprou pouco fill.

## Como vou testar sem confundir (vale para as 5 subtasks)
- Quarta 16/12 à tarde: **RCS e pushalert** sobem offerwall (+10%/degrau); everinbox, welcomedrip e wpp ficam sem mexida de offerwall e servem de controle.
- Quinta 17/12: **everinbox e welcomedrip** entram; RCS e pushalert seguram o degrau atingido. Sexta: wpp (top_rec/interstitial).
- Sem mexida sábado e domingo (Pluxee cai ~85% no sábado e volta na segunda, Fernanda 12/12). Leitura final **segunda e terça (21–22/12)**, mesmos dias da base 14–15/12. Fechamento 23/12.
- Regra comum: mantém se RPMR do offerwall líquido do controle ≥ +5% e MR não cai mais de 5 p.p.; reverte se ≤ -5% ou MR cai mais de 5 p.p. Janela: RCS 3h, everinbox/pushalert 6h, welcomedrip dia fechado.
- Mexida já feita hoje (Pricing, 09h17, Ismael Silva): pushalert offerwall $64 → $72 e outras regras com +10% a +15%. O degrau do pushalert conta a partir dessa mexida.

## Conferência dos dados (mais de um lugar)
| Dado | Fontes cruzadas | Resultado |
|---|---|---|
| Receita por source 10–16/12 | GAM (CHANNEL utm_source) × Mesh (view channel_source) | idêntica até $0,01 (ex.: 15/12 RCS $265,15; wpp $383,73; pushalert $94,24; welcomedrip $60,43/60,44; everinbox $131,48) |
| RPMS 15/12 | meu cálculo × relatório diário do ClickUp (16/12) | iguais (167,8; 77,8; 20,0; 56,9; 51,4) |
| Sessões | Mesh session_starts × histórico local (04–13/12) | iguais |
| Regra de piso e histórico | Pricing (histórico, 323 mudanças 10–16/12 por Ismael Silva, origem tela) × Pricing atual (list_rules) | coerentes; histórico começa em 10/12 14h19 |
| eCPM por hora | GAM por hora × controle de outros sites da FDR (GAM) × Slack | coerentes |
| Compradores | Mesh (gam_report_advertisers_classified_daily) × Slack (Fernanda, Arthur, Lucas) | coerentes (Pluxee, Intermedium, Enova) |
| Metas | Hub (Metas do Squad dez/2026) × metas do relatório diário (Marcillio, 03/12) | **divergem** (ver abaixo) |

## Pendências e limites (preciso que você veja antes de postar)
1. **Metas divergentes.** Usei as do relatório diário (Marcillio, 03/12): RCS $230, wpp $90, pushalert $50, welcomedrip $105, everinbox $65. O Hub (Metas do Squad, dezembro) mostra RCS $248,7, wpp $88, pushalert $50,5, welcomedrip $111,4, everinbox $73,7. Vale confirmar com o Marcillio qual vale.
2. **Dash (Projetor de Metas) não consultei:** o Hub negou acesso à sua conta ("Gestão de Squad"). RPMS e metas ficaram conferidos por GAM, Mesh, Pricing, ClickUp e Hub (metas), não pelo Dash de ROAS.
3. **A tabela do comentário anterior do Marcillio não apareceu:** o comentário 70979 só tem "onde estão as ações?" e a sua resposta. Se era imagem ou anexo, não consegui ler. Recalculei tudo do zero.
4. **A ação original da task muda.** A descrição diz "reduzir as regras de preço". O dado não sustenta mais cortes; os planos propõem congelar cortes e recompor em degraus com controle. Isso contradiz o que está escrito na task e vale você concordar antes de postar.
5. **Dia 16/12 parcial** ficou de fora das médias. O histórico de Pricing aparece a partir de 10/12 14h19, então os cortes da manhã de 10/12 não estão nas contagens.
6. A causa "mercado vs. corte" é **hipótese (nível 3)**: não separei as duas partes.
7. Não verifiquei: motivo da queda de sessões do RCS/everinbox/welcomedrip, os 502 do rcs-proxy, mix de segmentos do everinbox e funil por passo do drip (os planos já tratam como ponto em aberto, sem afirmar causa).

8. Os cinco planos foram comentados nas subtasks do ClickUp em 16/12 (sem a seção "Falta checar"); o da Meta foi postado depois (mesmo dia), a pedido.
9. **Meta, conferência:** GAM × Mesh no site oguiadocredito.com batem (≤ $0,20); o Mesh por channel_source soma também chat1.oguiadocredito.com (+$39,56 em 15/12), então filtrei por site. Metas divergem (relatório $160, Hub $173,2). Gasto de Meta Ads veio só do Mesh (agg_facebook_campaign_metrics por domínio). Mesh e GAM divergem em requisições por sessão (-21% × -3%).
10. Pluxee não voltou na segunda 14/12 nem na terça 15/12 (Meta: 87 impressões/dia contra 1.127): o risco "demanda volta na segunda" dos outros planos não se confirmou.

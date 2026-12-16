**Plano de ação · RCS (adsup_br1_rcs) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- RPMS do RCS caiu de **$254,1** (média 08–10/12) para **$154,6** (média 14–15/12), **-39%**. Último dia fechado, 15/12: **$167,8 = 73% da meta de $230** (14/12: $138,6 = 60%). Hub mostra meta de $248,7 para dezembro (ver nota no índice).
- Quebra na sexta 11/12 (tarde): eCPM do RCS foi de $69,0 para $41,3 (**-40%**). Sessões/dia: 2.486 → 1.440.
- Domínio: oguiadocredito.com (rede FDR). Fonte dos números: GAM + Mesh (batem no centavo: 15/12 $265,15 nos dois) + relatório diário do ClickUp (RPMS 15/12 $167,82).

**2. Causa raiz (testada no dado)**
- Decomposição do RPMS (soma fecha em -$99,5): **eCPM -$103,0**, fill +$7,2 (33,5% → 34,7%), requisições/sessão -$3,6 (10,99 → 10,79). **A causa é eCPM (demanda), não match rate.**
- Onde: offerwall eCPM $147,7 → $83,9 (-43%) e rebids $121,6 → $54,4 (-55%); juntos eram 74% da receita. Top_rec -23%, interstitial -10%. MR do offerwall ficou em 48,8% → 50,1%.
- Quem: AdWords small businesses de $176 para $51/dia no RCS (eCPM $62 → $35,5, impressões 2.837 → 1.436, **-$125/dia**); saíram Enova (-$48/dia, 800 → 174 imp) e Pluxee (-$37/dia, 427 → 56 imp); CloudWalk compra mais impressão (633 → 771) pagando bem menos (eCPM $93 → $42).
- Rede: mesmo período, eCPM nos sites da FDR sem mudança nossa: minimalguy -19%, ocarronovo -17%, cashurio -25%, financashoje -28%, guiafinanzzas -46% (OGC -44%). Parte é mercado. Slack #creditavel-monetização 12/12 (Lucas, Fernanda, Arthur) confirma saída de Pluxee/Reallizi e queda de preço de Intermedium/BTG na FDR.
- Hora a hora (5 sources, 11/12 contra 10/12): eCPM -4% (0–10h), -10% (10–15h), -19% (15–18h), -30% (18–24h); 12/12 -33% a -40% em todas as horas. Queda em degraus, não abrupta.
- **Nível de evidência: 3 (antes e depois) com controle parcial.** Não consigo separar mercado de efeito dos meus cortes (ver "o que já foi tentado").

**O que já foi tentado (Pricing, autor Ismael Silva):** piso do offerwall /rec/emprestimo-super-sim-3: $200 → $180 (11/12 10h19) → $140 (18h32) → $100 (19h25) → $90 (12/12) → $94 (14/12) → $86 (15/12). **-57%.** Resultado: MR do offerwall subiu só 1,3 p.p. e o eCPM caiu 43%. Cortar mais não ataca a causa (demanda).

**3. Ação (ligada à causa)**
- Parar de cortar piso no RCS. Congelar corte; a causa é demanda, o piso já não é o que limita o MR.
- Recompor gradualmente o piso do offerwall (e rebids), degraus de +10% (86 → 95 → 105 → 115 → 125 → 138), máximo 2 degraus/dia, **teto da semana $140** (meio caminho até o piso pré-quebra de $200).

**4. Hipótese e critério de decisão**
- Hipótese: com MR do offerwall travado em ~50% mesmo com piso 57% menor, subir o piso custa pouco fill e recupera eCPM.
- Janela: 3h por degrau; compara receita por requisição (RPMR) do offerwall+rebids nas mesmas horas do dia anterior, descontando a variação do controle (everinbox, welcomedrip e wpp ficam sem mexida de offerwall até quinta).
- **Mantém e sobe o próximo degrau** se RPMR líquido do controle ≥ +5% e MR do offerwall ≥ MR de antes -5 p.p. **Reverte um degrau** se RPMR líquido ≤ -5% ou MR cair mais de 5 p.p. Entre os dois: segura mais uma janela.

**5. Resultado esperado (meta, hipótese; não é previsão)**
- Média dos dias fechados **21 e 22/12 (seg e ter, mesmo tipo de dia da base 14–15/12): RPMS ≥ $190** (83% da meta de $230, 🟡).
- Conta: eCPM $50 (+21% sobre $41,3) × fill 34,7% × 10,8 req/sessão ≈ $187. Chegar a $230 exige eCPM ≈ $61, o que depende do mercado voltar; reavalio em 23/12.

**6. Rotina de atualização**
- Todo dia útil às 10h, nesta subtask: RPMS do dia fechado contra a meta, fatores, e o antes/depois das rodadas do dia anterior.
- A cada rodada (mudança de piso), até 1h depois da janela: hora, regra de → para, RPMR e MR do offerwall antes/depois, variação do controle, decisão (manter, segurar, reverter).
- Sem mexida no fim de semana (19–20/12): Pluxee cai cerca de 85% no sábado e volta na segunda (Fernanda, 12/12), o que contaminaria a leitura. Fechamento em 23/12 contra o esperado.

**7. Riscos**
- Subir o piso reduz impressões do offerwall; se a demanda de AdWords small businesses não voltar, perco fill sem ganhar eCPM. Perda limitada: cada -1 p.p. de MR do offerwall ≈ -2% das impressões dele (≈ $2/dia).
- Demanda voltando por conta própria no mesmo dia (ex.: Pluxee na segunda) vai parecer efeito do piso; por isso o controle e a regra "líquido do controle".
- Sessões do RCS caíram de 2.662 (11/12) para 965 (13/12) e há alertas de erro 502 do rcs-proxy (11, 13 e 15/12, #adsup-rcs-alertas). Volume menor não muda RPMS, mas reduz receita total; ainda não testei se há ligação.

**8. Critério para mudar de rota**
- Depois de **3 degraus** sem RPMR líquido ≥ +5%, paro de mexer no piso e troco a hipótese para nível de comprador: abrir AdWords small businesses, Enova e Pluxee por bloco (Mesh, gam_report_advertisers) e, se estiverem fora do leilão, levar ao Marcillio/Terry como demanda da rede, não como piso.
- Se RPMS ficar abaixo de $170 em 22/12, não repito a hipótese de piso em 23/12.

**Falta checar:** ligação entre os 502 do rcs-proxy e a queda de sessões (Terry); se Pluxee/Enova voltaram na segunda.

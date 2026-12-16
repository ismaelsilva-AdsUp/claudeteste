**Plano de ação · Meta (utm_source=meta) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- RPMS da Meta caiu de **$164,6** (média 08–10/12) para **$87,8** (média 14–15/12), **-47%**. Último dia fechado, 15/12: **$90,4 = 57% da meta de $160** (🔴); 14/12: $84,0 = 53%. O Hub mostra meta de $173,2 para dezembro (as duas metas divergem).
- Até 10/12 a Meta estava no verde: de 01 a 10/12 o RPMS ficou entre $158 e $182 (98% a 114% da meta). Em 11/12 caiu para $139 (87%) e em 12/12 para $90.
- **A receita caiu mais que o RPMS porque o volume também caiu:** sessões/dia 12.168 → 6.058 (**-50%**) e receita/dia $2.003 → $532 (**-73%**). Gasto da Meta Ads no oguiadocredito: $3.241 (10/12) → $2.457 (11/12) → $884 (12/12) → $572 (13/12) → $766 (14/12) → $1.169 (15/12). Quem define verba é Aquisição; este plano trata do RPMS.
- Domínio: oguiadocredito.com (site oguiadocredito.com, sem o subdomínio chat1). Fonte: GAM + Mesh batem (15/12 $644,39 nos dois; diferença máxima de $0,20 em 10/12) + base do relatório diário.

**2. Causa raiz (testada no dado)**
- Decomposição do RPMS (soma fecha em -$76,9): **eCPM -$72,9** ($95,6 → $52,7, -45%), requisições/sessão -$28,1 (6,34 → 5,04), fill **+$24,1** (27,2% → 33,1%). **A causa é eCPM (demanda).** Fill subiu porque cortei piso, mas pagou só $24 contra $73 perdidos.
- **Por bloco (GAM, 08–10/12 contra 14–15/12):**
  - Offerwall base: eCPM $247,1 → $119,3 (**-52%**), receita por requisição $0,206 → $0,099 (-52%). Match rate de 37,3% → 46,0% (+8,7 p.p.), mas impressões por requisição ficaram iguais (83,3% → 83,2%).
  - Rebids do offerwall (rb-1 a rb-6): eCPM $184,9 → $75,6 (**-59%**). Eram 31% da receita.
  - Top_rec: $36,6 → $25,0 (-32%), MR 54,9% → 54,7%. Interstitial: $23,6 → $19,4 (-18%).
- **Teste dentro da própria source:** os rebids ficaram com piso 0 em todo o histórico que consegui ler (desde 10/12 14h19; o único teste foi 15/12, 12h a 14h20, revertido) e perderam mais eCPM (-59%) que o offerwall, que sofreu o corte de piso (-52%). Se o corte de piso fosse a causa, o bloco sem corte não cairia mais.
- **Piso não segurou volume:** o piso do offerwall em /rec/emprestimo-supersim foi de $290 (10/12) para $100 (14/12), e as impressões por requisição não subiram. Cortar mais não ataca a causa.
- **Hora a hora (11/12 contra 10/12, eCPM):** 9h +10%, 11h–14h -7% a -13%, 15h -5%, 16h -24%, 17h -42%, 18h -39%. É o mesmo desenho em degraus das outras 5 sources.
- **Quem (RPMS por mil sessões, 08–10/12 → 14–15/12):** AdWords small businesses $38,0 → $22,0 (-$16,0); Pluxee $15,0 → $1,5 (-$13,6; 1.127 → 87 impressões/dia); Banco Intermedium $16,5 → $8,5 (-$8,0); Enova $9,5 → $1,9 (-$7,6); CloudWalk $16,2 → $10,3 (-$6,0; eCPM $127 → $49). Os 5 explicam -$51,1 dos -$76,9.
- **Rede FDR no mesmo período (controle):** minimalguy -19%, ocarronovo -17%, cashurio -25%, financashoje -28%, guiafinanzzas -46% (OGC -44%). Parte é mercado. Slack #creditavel-monetização 12/12 confirma saída de Pluxee/Reallizi e queda de preço de Intermedium/BTG na FDR.
- **Nível de evidência: 3** (antes e depois com controle parcial). Os cortes de piso de 11/12 caíram nas mesmas horas em que o eCPM despencou (16h–18h); não consigo separar mercado de corte.
- Pluxee **não voltou** na segunda 14/12 nem na terça 15/12 (87 impressões/dia contra 1.127), ao contrário do que se esperava.

**O que já foi tentado (Pricing):** piso do offerwall /rec/emprestimo-supersim: $290 (10/12) → $140 (11/12 19h21) → $170 → $210 (12/12, Jader) → autopilot $205/$190/$180 → $150 → $170 → $140 → **$100** (14/12 11h, motivo "teste") → $150 (14/12 17h32) → $135 → $115 → $100 (15/12) → $125 (16/12 01h50, Jader) → $140 → $170 (16/12 09h16) → **$190 (16/12 11h12, Jader)**. Desde 10/12 14h19 foram 119 mudanças manuais minhas, 4 do Jader e 12 do autopilot só na Meta. Rebids: piso 0; teste de 15/12 (rb-1 $200 a rb-6 $50) ficou 2h20 e foi revertido, sem leitura.

**3. Ação (ligada à causa)**
- **Parar de cortar piso na Meta.** A causa é demanda e o corte já não compra impressão.
- **Um dono só para a regra do offerwall** (/rec/emprestimo-supersim): hoje eu e o Jader mexemos na mesma regra (09h16 $170, 11h12 $190). Combinar com o Jader quem mexe durante o teste; sem isso a leitura não fecha.
- Recompor o offerwall base em degraus de ~+10%, **a partir de $190**: 190 → 210 → 230 → 250, máximo 2 degraus por dia, **teto da semana $250** (86% do piso pré-quebra de $290).
- Rebids (piso 0): só entram depois que o offerwall base tiver leitura. Teste separado, 6h, uma faixa por vez.

**4. Hipótese e critério de decisão**
- Hipótese: o corte de piso não elevou impressões por requisição, então recompor o piso custa pouco fill e devolve eCPM no offerwall.
- Janela: **6h por degrau** (offerwall da Meta tem ~2.300 impressões/dia; se a janela tiver menos de 300 impressões, estendo até fechar o dia). Compara receita por requisição (RPMR) do offerwall+rebids nas mesmas horas do dia anterior, descontando a variação do controle (wpp, everinbox e welcomedrip, sem mexida de offerwall até quinta).
- Primeira janela limpa: hoje a partir de **13h12** (a proteção do último ajuste vai até 13h12); 09h16 e 11h12 não contam.
- **Mantém e sobe** se RPMR líquido do controle ≥ +5% e MR do offerwall ≥ 35% (pré-quebra: 37,3%). **Reverte um degrau** se RPMR líquido ≤ -5% ou MR < 35%. Entre os dois: segura mais uma janela.

**5. Resultado esperado (meta, hipótese; não é previsão)**
- Média dos dias fechados **21 e 22/12: RPMS ≥ $100** (63% da meta de $160, 🔴 ainda).
- Conta: eCPM $60 (+14% sobre $52,7) × fill 33% × 5,04 requisições/sessão ≈ $100. Se o fill voltar para 30% com a alta do piso, precisa de eCPM ≈ $66.
- **$160 não é prometido para essa semana:** exige eCPM ≈ $96 (o do pré-quebra), que depende do mercado voltar. Reavalio em 23/12.

**6. Rotina de atualização**
- Todo dia útil às 10h, nesta subtask: RPMS do dia fechado contra a meta, fatores, sessões e gasto, e o antes/depois das rodadas do dia anterior.
- A cada degrau, até 1h depois da janela: hora, regra de → para, RPMR e MR do offerwall antes/depois, variação do controle, decisão (manter, segurar, reverter).
- Sem mexida no fim de semana (19–20/12). Leitura em 21 e 22/12; fechamento em 23/12.

**7. Riscos**
- Duas pessoas na mesma regra: contamina a leitura. Mitigação: um dono por rodada.
- Volume baixo (4.600 a 7.100 sessões/dia): offerwall pode ter poucas impressões por janela; um comprador sozinho muda a leitura. Mitigação: janela mínima de 300 impressões ou dia fechado.
- Subir o piso reduz impressões do offerwall: cada -1 p.p. de MR dele ≈ -2% das impressões ≈ $6/dia no volume atual.
- Verba: a receita total depende do gasto de Meta Ads (-61% contra 08–10/12), que não é decisão deste plano. ROAS programático da Meta (receita GAM ÷ gasto Meta Ads do domínio): ~81% (08–10/12) → ~55% (14–15/12); meta de Aquisição no Hub: 85%. Calculei só com Mesh; não consegui conferir no Dash (sem acesso ao Projetor).
- Divergência de requisições: o Mesh mostra -21% de requisições por sessão, mas o AD_REQUESTS do GAM por sessão ficou praticamente estável (2,24 → 2,18). Não usei isso como causa.

**8. Critério para mudar de rota**
- Depois de **3 degraus** sem RPMR líquido ≥ +5%, paro o piso e passo para comprador: AdWords small businesses (-$16 de RPMS), Pluxee (-$13,6) e Enova (-$7,6). Levo ao Marcillio/Terry como demanda da rede, não como piso.
- Se o RPMS ficar abaixo de $85 em 22/12, não repito a hipótese de piso em 23/12 e proponho rever a meta da Meta ($160 no relatório, $173,2 no Hub).

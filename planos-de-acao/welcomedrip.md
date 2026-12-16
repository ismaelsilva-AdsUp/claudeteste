**Plano de ação · Welcomedrip (welcomedrip) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- RPMS do welcomedrip: **$94,2** (média 08–10/12) → **$57,6** (14–15/12), **-39%**. **15/12: $56,9 = 54% da meta de $105** (14/12: $58,9 = 56%). Hub mostra $111,4.
- Antes da quebra já estava em 🟡/🔴: 04–11/12 entre $84 e $99 (80% a 94% da meta).
- Sessões/dia: 1.709 → 854. Domínio: oguiadocredito.com. Fonte: GAM + Mesh (15/12 receita $60,44 nos dois) + relatório diário ClickUp ($56,86).

**2. Causa raiz (testada no dado)**
- Decomposição (soma fecha em -$36,6): **eCPM -$26,8** ($64,5 → $45,0, -30%), **requisições/sessão -$10,4** (3,43 → 2,98), fill +$0,6 (42,6% → 43,0%). **Duas causas, nenhuma é match rate.**
- eCPM: offerwall $163,9 → $98,5 (-40%), top_rec $32,0 → $24,6 (-23%). Compradores: AdWords small businesses $41 → $11/dia (imp 712 → 250); CloudWalk -$12/dia (eCPM $85 → $47); Enova -$9; Intermedium -$8.
- Densidade: pageviews por sessão foram de 2,36 (10/12) para 1,97 (15/12), **-16%**. É navegação do funil, não preço, e piso não ataca isso.
- Piso: no offerwall o corte de $215 para $82 (-62%) subiu o MR em 6,9 p.p. (47,2% → 54,1%) mas o eCPM caiu 40%. MR do top_rec ficou igual (70,9%).
- Rede FDR: -17% a -46% no mesmo período (parte mercado).
- **Nível de evidência: 3.** A parte de densidade (-16% de pageview/sessão) ainda é descrição, sem causa: ver "Falta checar".

**O que já foi tentado (Pricing, Ismael Silva):** piso do offerwall /rec/emprestimo-super-sim-3: $215 → $200 → $170 → $140 (11/12) → $110 (12/12) → $90 (14/12) → $82 (15/12), **-62%**. 11–12/12: 13 cortes e 6 aumentos (média -4,8%); 13–16/12: mais 3 cortes (média -7,4%). Fill do source ficou em 43% e eCPM caiu: repetir cortes é repetir o que não funcionou.

**3. Ação (ligada à causa)**
- Congelar cortes. Recompor o offerwall em degraus de +10% a partir de $82 (82 → 90 → 99 → 109 → 120 → 132), **teto da semana $150**, a partir de quinta 17/12 (rcs e pushalert vão primeiro; welcomedrip é controle até lá).
- Abrir o funil do welcomedrip por passo do drip (mensagem 1, 2, 3...) para entender a queda de 16% em pageviews/sessão antes de mexer em qualquer coisa de densidade (com Terry, dono da régua).

**4. Hipótese e critério de decisão**
- Hipótese 1 (piso): com MR 54% e meta do Hub de 72%, subir o offerwall recupera eCPM com perda pequena de fill.
- Janela: **dia fechado** por degrau (offerwall tem ~305 impressões/dia; 3h ou 6h é ruído). Compara RPMR do offerwall com o dia anterior, líquido do controle (wpp e everinbox sem mexida de offerwall na mesma janela).
- **Mantém e sobe** se RPMR líquido ≥ +5% e MR ≥ 50%. **Reverte** se RPMR líquido ≤ -5% ou MR < 50%.
- Hipótese 2 (densidade): se a composição por passo do drip mudou (mais sessões nos passos de menos pageview), o RPMS não volta com piso; vira ação de funil.

**5. Resultado esperado (meta, hipótese)**
- Média de **21 e 22/12: RPMS ≥ $72** (69% da meta, 🔴). Conta: eCPM $52 × fill 43% × 3,2 req/sessão ≈ $72. Com densidade de volta em 3,43 e eCPM $55, chegaria a ~$81. Não prometo $105 nessa semana: nem antes da quebra o source fechou a meta.

**6. Rotina de atualização**
- Dia útil às 10h: RPMS do dia, fatores (incluindo pageview/sessão), antes/depois da rodada do dia anterior. Cada degrau: hora, regra de → para, RPMR e MR do offerwall antes/depois, controle, decisão. Sem mexida no fim de semana. Fechamento em 23/12.

**7. Riscos**
- Volume pequeno (~305 impressões de offerwall/dia): um comprador sozinho muda o dia, o teste pode dar falso positivo ou falso negativo. Mitigação: janela de dia inteiro e 2 dias antes de concluir.
- Sessões caíram pela metade (1.709 → 854): menos disparos do drip reduzem receita total mesmo com RPMS recuperado.
- Subir piso com MR já abaixo da meta do Hub (68% contra 72%) pode afastar mais o fill.

**8. Critério para mudar de rota**
- Após **2 degraus** (2 dias) sem RPMR líquido ≥ +5%, paro o piso e passo para funil/densidade (hipótese 2) com o Terry.
- Se o RPMS ficar abaixo de $65 em 22/12, levo ao Marcillio a revisão da meta de $105 (nem na semana boa de 04–11/12 ela foi atingida).

**Falta checar:** composição por passo do drip e por que pageview/sessão caiu (Terry); se CloudWalk comprando menos e mais barato é efeito de piso nosso ou do preço dele.

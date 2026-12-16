**Plano de ação · Everinbox (everinbox) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- RPMS do everinbox: **$66,2** (média 08–10/12) → **$48,4** (14–15/12), **-27%**. **15/12: $51,4 = 79% da meta de $65** (a 0,9 p.p. do 🟡); 14/12: $45,4 = 70%. Hub mostra meta de $73,7.
- Sessões/dia: 5.289 → 2.523. Domínio: oguiadocredito.com. Fonte: GAM + Mesh (15/12 receita $131,48 nos dois) + relatório diário ClickUp ($51,44).

**2. Causa raiz (testada no dado)**
- Decomposição (soma fecha em -$17,8): **eCPM -$22,9** ($47,7 → $31,9, -33%), fill -$1,7 (44,6% → 43,3%), requisições/sessão **+$6,8** (3,11 → 3,50, segurou o resultado). **Causa: eCPM.**
- Onde: offerwall eCPM $99,9 → $62,0 (-38%) e **MR do offerwall 60,7% → 50,1% (-10,6 p.p.)**; top_rec eCPM $24,1 → $18,8 (-22%). Offerwall = 68% da receita pré-queda.
- **Teste do piso:** o offerwall caiu de $150 para $70 (-53%) e o MR do offerwall **caiu** em vez de subir. Se o piso fosse o limite, o MR teria subido. Conclusão: o piso não prende o MR do everinbox, a demanda saiu do offerwall.
- Compradores: AdWords small businesses $121 → $37/dia (eCPM $42 → $27, impressões 2.870 → 1.366, **-$84/dia**); Enova -$25; Pluxee -$20 (348 → 51 imp); Banco Intermedium -$18 (eCPM $78 → $50).
- Rede FDR: -17% a -46%; everinbox -33%. Mercado explica boa parte.
- MR da source: 66–78% em 04–10/12, 68% em 15/12; a meta do Hub é 76% (gap anterior à quebra).
- **Nível de evidência: 3.**

**O que já foi tentado (Pricing, Ismael Silva):** offerwall /rec/emprestimo-super-sim-3: $150 → $135 → $120 (11/12) → $80 → $70 (12/12); /rec/emprestimo-neon: $140 → $125 → $100 → $80 → $72 (14/12). 11–12/12: 21 cortes e 9 aumentos (média -5,2%); 13–16/12: 3 cortes e 5 aumentos (média +1,5%). O corte não recuperou MR. Repetir é repetir o que não funcionou.

**3. Ação (ligada à causa)**
- Congelar cortes do everinbox.
- Recompor o offerwall em degraus de +10% (super-sim-3: 70 → 77 → 85 → 93 → 102 → 110; neon: 72 → 79 → 87 → 96 → 105), **teto da semana $110 e $105**, a partir de quinta 17/12 (rcs e pushalert vão primeiro; everinbox é controle até lá).
- Em paralelo, checar a base: sessões caíram 52% (5.289 → 2.523/dia). Se o mix de segmentos enviados mudou, o eCPM por sessão muda sem relação com piso.

**4. Hipótese e critério de decisão**
- Hipótese: como o piso 53% menor não devolveu MR, subi-lo custa pouco fill e recupera eCPM no offerwall.
- Janela: 6h por degrau (offerwall do everinbox tem ~1.082 impressões/dia). Compara RPMR do offerwall com as mesmas 6h do dia anterior, líquido do controle (wpp e welcomedrip sem mexer de offerwall).
- **Mantém e sobe** se RPMR líquido ≥ +5% e MR do offerwall ≥ 45%. **Reverte um degrau** se RPMR líquido ≤ -5% ou MR < 45%.

**5. Resultado esperado (meta, hipótese)**
- Média de **21 e 22/12: RPMS ≥ $57** (88% da meta de $65, 🟡). Conta: eCPM $38 × fill 43,3% × 3,5 req/sessão ≈ $57,6. Para $65 exige eCPM ≈ $43 (-10% sobre o pré-quebra), o que depende do mercado; reavalio em 23/12.

**6. Rotina de atualização**
- Dia útil às 10h: RPMS do dia fechado, fatores, antes/depois das rodadas do dia anterior. Cada degrau: hora, regra de → para, RPMR e MR do offerwall antes/depois, controle, decisão; até 1h depois da janela. Sem mexida no fim de semana. Fechamento em 23/12.

**7. Riscos**
- MR do offerwall já em 50%: se a demanda continuar saindo, um piso mais alto aprofunda a perda de impressão num bloco que vale 68% da receita.
- Menor volume de sessões: receita total do everinbox cai mesmo com RPMS recuperado.
- Sazonalidade de e-mail: segunda tem pico de sessões; usar controle para não creditar ao piso.

**8. Critério para mudar de rota**
- Após **3 degraus** sem RPMR líquido ≥ +5%, deixo o piso e passo para (a) comprador: AdWords small businesses (-$84/dia), Enova e Pluxee no everinbox; (b) segmento/volume do disparo com o time de retenção.
- Se RPMS < $50 em 22/12, levo ao Marcillio a revisão da meta ($65 no relatório, $73,7 no Hub) para o resto do mês.

**Falta checar:** mix de segmentos do disparo (sessões -52%); se a diferença entre meta do Hub ($73,7) e do relatório ($65) é de definição.

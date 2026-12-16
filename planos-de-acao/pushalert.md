**Plano de ação · Pushalert (pushalert) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- RPMS do pushalert: **$43,1** (média 08–10/12) → **$22,6** (14–15/12), **-48%**. **15/12: $20,0 = 40% da meta de $50** (14/12: $25,0 = 50%). Hub mostra $50,5.
- Mesmo antes da quebra já estava abaixo: 04–10/12 entre $34 e $48 (média simples $41,7 = 83% da meta). Nunca passou de $50 em dezembro.
- Domínio: oguiadocredito.com. Fonte: GAM + Mesh (15/12 receita $94,24 nos dois) + relatório diário ClickUp (RPMS $20,03).

**2. Causa raiz (testada no dado)**
- Decomposição (soma fecha em -$20,5): **eCPM -$20,1** ($80,7 → $42,8, -47%), requisições/sessão -$7,7 (2,73 → 2,15), fill +$7,3 (19,6% → 24,6%). **Causa principal: eCPM (demanda).** O fill subiu porque cortei piso, mas pagou só $7 contra $20 perdidos.
- Match rate da source: 38,5% (10/12) → **62,8%** (15/12), já **acima da meta do Hub (55,4%)**. O corte de piso comprou MR neste source (offerwall 43,4% → 51,6%, +8,2 p.p.), mas o eCPM do offerwall foi de $159,8 para $81,5 (-49%) e dos rebids de $119 para $51 (-57%). Offerwall + rebids eram 85% da receita.
- Compradores: AdWords small businesses $68 → $26/dia (eCPM $74 → $40); Banco Intermedium -$21/dia (eCPM $110 → $50); Enova -$10; Pluxee -$9.
- Rede FDR no mesmo período: -17% a -46% de eCPM. Pushalert (-47%) está no topo da faixa: há parte local provável, **não separável** do mercado com o dado de hoje.
- **Densidade estrutural:** 2,15 requisições/sessão (o menor do projeto; everinbox 3,5) e 1,26 pageview por sessão. Mesmo que o eCPM voltasse a $80, o RPMS ficaria em ~$42. **A meta de $50 não se alcança só por piso.**
- **Nível de evidência: 3.**

**O que já foi tentado (Pricing, Ismael Silva):** piso do offerwall /rec/emprestimo-super-sim-3: $180 → $170 → $155 (11/12) → $125 → $90 (18h32 e 19h25) → $82 (12/12) → $72 (14/12) → $64 (15/12), **-64%**; hoje (16/12 09h17) subi para $72 (+12,5%). Cortes 11–12/12: 13 cortes/3 aumentos, média -10%.

**3. Ação (ligada à causa)**
- Fim dos cortes. Recompor o piso do offerwall em degraus de +10% a partir de $72 (72 → 79 → 87 → 96 → 105 → 115), **teto da semana $125**, enquanto o MR da source ficar acima de ~56% (meta do Hub 55,4%). Aqui há folga real de fill; esse é o motivo de o pushalert ser o primeiro a testar.
- Levar ao Marcillio/Terry o tema de densidade (2,15 requisições/sessão), que o piso não resolve.

**4. Hipótese e critério de decisão**
- Hipótese: com MR em 63% e meta de 55%, subir o offerwall devolve eCPM sem derrubar o MR abaixo de 56%.
- Janela: 6h por degrau (offerwall do pushalert tem ~756 impressões/dia; 3h seria ruído). Compara RPMR do offerwall+rebids com as mesmas 6h do dia anterior, líquido do controle (everinbox, welcomedrip e wpp sem mexer até quinta).
- **Mantém e sobe** se RPMR líquido ≥ +5% e MR do offerwall ≥ 46%. **Reverte um degrau** se RPMR líquido ≤ -5% ou MR do offerwall < 46%. Entre os dois: segura outra janela.

**5. Resultado esperado (meta, hipótese)**
- Média de **21 e 22/12: RPMS ≥ $30** (60% da meta, 🔴 ainda). Conta: eCPM $60 (valor da meta do Hub) × fill 24,6% × 2,15 req/sessão ≈ $32.
- **$50 não é prometido para essa semana**: precisaria de ~3,4 req/sessão. Isso depende de densidade, fora do piso.

**6. Rotina de atualização**
- Dia útil às 10h: RPMS do dia fechado, MR da source vs 55,4%, fatores, antes/depois das rodadas do dia anterior.
- Cada degrau: hora, regra de → para, RPMR e MR do offerwall antes/depois, controle, decisão; até 1h após fechar a janela. Sem mexida no fim de semana. Fechamento em 23/12.

**7. Riscos**
- Corte de volume: o offerwall + rebids é 85% da receita; subir demais pode derrubar fill antes de a janela de 6h mostrar. Mitigação: o degrau de 10% e o limite de MR 46%.
- Já existe uma mexida de hoje (09h17, $64 → $72, proteção ativa até 11h17): a primeira leitura do degrau precisa ser feita a partir dela, não de zero.
- Pico de demanda de segunda (Pluxee) mascara o efeito.

**8. Critério para mudar de rota**
- Após **3 degraus** sem RPMR líquido ≥ +5%, piso deixa de ser a hipótese. Passo para (a) densidade (rebid/pageview por sessão, com Terry e Conteúdo) e (b) comprador: Banco Intermedium eCPM $110 → $50 e AdWords small businesses no pushalert.
- Se em 22/12 o RPMS estiver abaixo de $25, trocar a meta do mês para uma meta intermediária proposta ao Marcillio, em vez de continuar ajustando piso.

**Falta checar:** por que o pushalert tem 1,26 pageview/sessão (fluxo do push); quanto do -47% é mercado e quanto é meu corte (só um teste com controle responde).

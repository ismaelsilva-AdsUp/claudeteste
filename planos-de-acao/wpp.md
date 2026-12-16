**Plano de ação · Wpp (wpp) · oguiadocredito.com · 16/12 · Dono: Ismael**

**1. Contexto (números)**
- Último dia de disparo antes da quebra, 04/12: RPMS **$92,0** (7.515 sessões). Em 05–13/12 não houve disparo (sessões 443 a 999/dia). Disparo voltou em 14/12 (2.756 sessões) e 15/12 (4.935).
- RPMS 14–15/12 (com disparo): **$76,1** (14/12 $73,1 = 81%; **15/12 $77,8 = 86% da meta de $90**; Hub mostra $88). Queda de **-17%** contra 04/12.
- Domínio: oguiadocredito.com. Fonte: GAM + Mesh (15/12 receita $383,73 nos dois) + relatório diário do ClickUp ($77,76).
- Comparo com 04/12 porque 08–10/12 não teve disparo (base de ~800 sessões não é comparável).

**2. Causa raiz (testada no dado)**
- Decomposição 04/12 → 14–15/12 (soma fecha em -$15,9): **eCPM -$22,2** ($50,3 → $38,6, -23%), requisições/sessão +$7,8 (4,20 → 4,61), fill -$1,4 (43,5% → 42,8%). **Causa: eCPM, não match rate.**
- Por bloco (04/12 → 14–15/12): offerwall $99,4 → $78,0 (-22%), top_rec $24,5 → $20,4 (-17%), interstitial $28,0 → $22,3 (-20%), rebid-1 $80,5 → $60,7 (-25%). Queda uniforme em todos os blocos, perto do que a rede FDR mostrou (-17% a -28%).
- **Controle natural:** o wpp quase não teve corte de piso (11–12/12: média -1,4% nas regras; offerwall $62 → $64) e o eCPM caiu 22%. Everinbox/welcomedrip (cortes fortes) caíram 27% a 33%; RCS e pushalert 40% a 47%. Indica que o mercado explica a maior parte no wpp.
- Compradores do wpp são pequenos (volume de 08–10/12 era baixo, sem base comparável): não dá para afirmar saída de anunciante no wpp.
- **Nível de evidência: 3.**

**O que já foi tentado (Pricing):** 11–12/12: 8 cortes e 8 aumentos (média -1,4%); 13–16/12: 4 cortes e 6 aumentos (média -1,5%). Sem corte grande; não é repetição de ação que falhou.

**3. Ação (ligada à causa)**
- **Não mexer no piso do offerwall nem dos rebids** (eCPM já caiu só o que o mercado caiu; MR do offerwall 62,8% está perto da meta do Hub de 67,7%).
- Testar +10% por degrau só onde há folga de fill: top_rec (MR 75,5%) e interstitial (MR 91,7%), até o MR do top_rec chegar perto de 70%.
- Confirmar com o Terry que o disparo diário segue (Slack/daily): sem disparo o RPMS do wpp não tem leitura.

**4. Hipótese e critério de decisão**
- Hipótese: subir top_rec e interstitial +10% eleva o eCPM desses blocos sem perder mais de 5 p.p. de MR.
- Janela: o disparo do dia (horas com mais de 800 sessões únicas), comparado ao disparo do dia anterior, com RCS/everinbox como controle.
- **Mantém** se RPMR do bloco ≥ +3% e MR do top_rec ≥ 70%. **Reverte** se RPMR cair mais de 3% ou MR < 70%.

**5. Resultado esperado (meta, hipótese)**
- Média dos dias de disparo em **21 e 22/12: RPMS ≥ $80** (89% da meta, 🟡). Ganho da ação própria é pequeno: +10% de eCPM em top_rec e interstitial ≈ +$2 de RPMS (conta minha).
- Chegar a $90 exige eCPM ≈ $45,7 (+18%), ou seja, depende do mercado voltar (04/12 foi $50,3). Reavalio em 23/12.

**6. Rotina de atualização**
- Dia útil às 10h nesta subtask: RPMS do dia de disparo, fatores, e se houve disparo (sessões por hora).
- A cada degrau: hora, regra de → para, RPMR e MR do bloco antes/depois, controle, decisão. Sem mexida no fim de semana. Fechamento em 23/12.

**7. Riscos**
- Dependência do disparo: dia sem disparo mostra RPMS de base minúscula (443 sessões em 13/12) e engana o farol.
- Ganho pequeno (+$2): se eu gastar rodadas no wpp e deixar RCS/everinbox sem atenção, o custo é de foco, não de receita.
- Subir top_rec pode tirar fill do bloco que sustenta 25% da receita do wpp.

**8. Critério para mudar de rota**
- Após **2 degraus** sem RPMR ≥ +3%, paro de mexer no piso do wpp e passo o esforço para volume e horário do disparo (com o Terry), porque o gap de $76 para $90 é principalmente mercado e escala.
- Se o disparo não voltar a ter pico (horas > 800 sessões únicas) por 2 dias seguidos, escalo ao Terry e tiro o wpp do farol até normalizar.

**Falta checar:** origem exata da retomada do disparo em 14/12 (Terry); comprador por comprador no wpp com base de disparo (04/12 como referência).

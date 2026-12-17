# Estrutura do bloco copiável (`#relatorio`)

O corpo do relatório aprovado de 17/12 (dados de quarta 16/12) está em `assets/body-modelo-17-12.html`. Copie esse arquivo, troque datas, números e textos, e mantenha as classes (`titulo-report`, `cc`, `relatorio`) e os ids (`relatorio`, `copiar-tudo`, `copiar-tabela`, `status`). É o formato enxuto: o Ismael cortou do bloco copiável o que não está listado abaixo.

## Ordem dentro de `#relatorio`

1. `titulo-report`: título com emoji geral. 🔴 se o ponderado do dia for <80%, 🟡 entre 80 e 99,9%, 🟢 ≥100%. O ponderado é calculado, mas só aparece no rodapé.
2. Uma linha: Site e Dados de.
3. Blocos por source: meta, wpp, rcs, welcomedrip, pushalert, everinbox.
4. `[METAS DE ROAS · SQUAD BR 1]`: título com farol do global do dia, linha Dados de, uma linha por canal, e Causa e Ação da aquisição.
5. `<p class="cc">cc: @Jader Peterson @Terry Damasio @Marcillio - AdOps Pleno InCred</p>`.

Fora do bloco copiável, no rodapé da página: farol, origem dos números, RPMS do projeto, ponderado, comparativo do site, rebid, ROAS necessário, nota das metas, ressalvas, sessões e conferência.

## Bloco de source

```
<p><strong>🔴 WPP · meta de RPMS $90</strong></p>
<ul>
  <li><strong>O que aconteceu:</strong>
    <ul>
      <li><strong>Quarta 16/12:</strong> 🔴 RPMS $69,96 (78% da meta; 86% na terça) · receita $401,99 (+5%) · 10.110 impressões (+4%) · eCPM $39,76 (+1%) · match rate 60,54% (66,87% na terça) · sessões 5.746 (+16%)</li>
    </ul>
  </li>
  <li><strong>Causa:</strong> 2 a 4 frases curtas, o medido primeiro, "Hipótese:" com o que falta, "leitura minha" no que é dedução.</li>
  <li><strong>Ação:</strong> Dono, prazo: o que fazer. Um ou dois passos.</li>
</ul>
```

- Só a **meta** leva, dentro de "O que aconteceu", mais duas linhas: "Contra a quarta anterior (09/12):" (receita, eCPM, quanto do site, quanto abaixo da meta) e "Sete dias (10 a 16/12):" (RPMS e % da meta). Sem "Por bloco".
- A variação (±%) de receita, impressões, eCPM e sessões é contra o dia imediatamente anterior. Em relatório de vários dias (segunda), uma linha por dia, encadeadas.
- Source verde: **Atenção** em vez de Causa e Ação.
- Source 🔴 ou 🟡: **Causa** e **Ação** sempre, as duas, em linhas separadas e resumidas. Exemplo de ação boa: "Ismael, na daily (09:30): pedir ao Gabriel e-mails enviados e destinatários por disparo em 09, 15 e 16/12." Nunca só "conferir" ou "acompanhar".

## Estilo

- Português do Brasil, direto, sem enrolação. Valores em US$ com vírgula decimal e ponto de milhar ($1.666,28).
- Diferencie sempre: dado medido, dedução ("conta minha") e hipótese. Hipótese nunca vira fato.
- Não use travessão longo no texto corrido.
- O percentual da meta de RPMS aparece com 0 casas, exceto quando a diferença para o limite do farol importa (ex.: 79,8%, a 0,2 ponto do 🟡).

## Rodapé da página (fora do `#relatorio`)

- **Fora do bloco copiável** e **Ressalvas:** o que o Ismael cortou do relatório mas ainda ajuda a auditar (projeto, ponderado, rebid, ROAS necessário, nota das metas, diferenças Hub × GAM, o que não foi verificado).
- **Como ler o farol:** régua, que o farol do título é o do período, e que na área de ROAS o farol de cada linha é o do acumulado do mês.
- **De onde vêm os números:** fontes, método de sessões, janelas, o que é conta própria.
- **Conferência:** diferença GAM × Mesh, cobertura das seis sources, e o que mudaria de farol pelo método de sessões únicas (use o `calc.py`, linha "unicas").

# Estrutura do bloco copiável (`#relatorio`)

O corpo completo do relatório de 14/12 (sexta, sábado e domingo) está em `assets/body-modelo-14-12.html`. Copie esse arquivo, troque datas, números e textos, e mantenha as classes (`titulo-report`, `cc`, `relatorio`) e os ids (`relatorio`, `copiar-tudo`, `copiar-tabela`, `status`).

## Ordem

1. `titulo-report`: título com emoji geral. 🔴 se o ponderado do período for <80%, 🟡 entre 80 e 99,9%, 🟢 ≥100%.
2. Site / Dados de / metas de RPMS.
3. **RPMS do projeto** (por dia, mais o período; quantos dias acima de $120 na janela recente, depois de conferir na série).
4. **Atingimento ponderado das seis sources com meta** (por dia: real × esperado e quanto abaixo; período; sete dias).
5. Comparativo de fim de semana contra o fim de semana anterior (receita do site, por source, eCPM do site, sites irmãos), só quando o relatório cobre sábado e domingo.
6. **Rebid** (receita, % da receita da meta, variação, requisições, RPMS sem rebid, descida das faixas).
7. Blocos por source: meta, wpp, rcs, welcomedrip, pushalert, everinbox.
8. `[METAS DE ROAS · SQUAD BR 1]`.
9. **Ressalvas**, depois `<p class="cc">cc: @Jader Peterson @Terry Damasio @Marcillio - AdOps Pleno InCred</p>`.

## Bloco de source

```
<p><strong>🔴 META · meta de RPMS $160</strong></p>
<ul>
  <li><strong>O que aconteceu:</strong>
    <ul>
      <li><strong>Sexta 11/12:</strong> 🟡 RPMS $139,26 (87% da meta) · receita $1.666,28 (-31%) · 20.339 impressões (-19%) · eCPM $81,93 (-15%) · match rate 32,68%</li>
      <li><strong>Sábado 12/12:</strong> … </li>
      <li><strong>Domingo 13/12:</strong> … </li>
      <li><strong>Três dias:</strong> RPMS …, receita … (x% do site), $… abaixo da meta; em sete dias, …</li>
    </ul>
  </li>
  <li><strong>Por bloco:</strong> (só na meta) lista, uma linha por bloco, dias lado a lado</li>
  <li><strong>Ação:</strong> …</li>
  <li><strong>Causa (daily de DD/MM):</strong> … | <strong>Provável causa (hipótese):</strong> …</li>
</ul>
```

- O farol do título é o do período junto (três dias); o farol de cada linha é o do dia.
- Em relatório de um dia só, a lista "O que aconteceu" tem uma linha do dia mais, se útil, a janela de sete dias.
- Variação (±%) de receita, impressões e eCPM é contra o dia imediatamente anterior ao dia da linha. Os dias do período são encadeados (sábado contra sexta, domingo contra sábado, sexta contra quinta).
- Source verde: use **Atenção** em vez de Ação/Causa.
- Source 🔴 ou 🟡: **Causa** e **Ação** sempre, as duas, em linhas separadas. Causa começa pelo que foi medido ou documentado (com fonte e data) e só então a hipótese, dizendo o que a sustenta e o que falta para confirmar. Ação é um passo concreto com dono e prazo (ex.: "Ismael: reverter o piso X só se a match rate de quarta não passar de Y; Terry: confirmar o custo da aquisição até a daily"), nunca só "conferir" ou "acompanhar".

## Estilo

- Português do Brasil, direto, sem enrolação. Valores em US$ com vírgula decimal e ponto de milhar ($1.666,28).
- Diferencie sempre: dado medido, dedução ("conta minha") e hipótese. Hipótese nunca vira fato.
- Não use travessão longo no texto corrido.
- O percentual da meta de RPMS aparece com 0 casas, exceto quando a diferença para o limite do farol importa (ex.: 79,8%, a 0,2 ponto do 🟡).

## Rodapé da página (fora do `#relatorio`)

- **Como ler o farol:** régua, que o farol do título é o do período, e que na área de ROAS o farol de cada linha é o do acumulado do mês.
- **De onde vêm os números:** fontes, método de sessões, janelas, o que é conta própria.
- **Conferência:** diferença GAM × Mesh, cobertura das seis sources, e o que mudaria de farol pelo método de sessões únicas (use o `calc.py`, linha "unicas").

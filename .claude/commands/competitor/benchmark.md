# Comando: /benchmark — Benchmarking Competitivo Completo

**CRÍTICO**: Sempre responda no idioma do usuário em toda a execução deste comando.

## O que Este Comando Faz

Orquestra 10 agentes especialistas para analisar concorrentes em profundidade, depois compila tudo em um documento de benchmarking profissional com brechas de mercado e oportunidades priorizadas. Inclui um revisor senior que garante nota mínima de 95/100 antes da entrega.

**Tempo estimado**: 25-45 minutos dependendo do número de concorrentes.
**Output**: `./docs/competitors/benchmark-[YYYY-MM-DD].md` + `./docs/competitors/benchmark-[YYYY-MM-DD].pdf`

## Pré-requisitos

Antes de executar, verifique:
- [ ] Você tem nomes ou URLs dos concorrentes para analisar
- [ ] `./skills/competitive-benchmarking/SKILL.md` existe

## Skills a Ativar

Ative `competitive-benchmarking` carregando:
1. `.claude/skills/competitive-benchmarking/SKILL.md`
2. `.claude/skills/competitive-benchmarking/references/benchmarking-framework.md`
3. `.claude/skills/competitive-benchmarking/references/gap-analysis.md`

## Componentes a Referenciar

- `.claude/components/interactive-questions.md` (se disponível)
- `.claude/components/date-helpers.md` (se disponível)

---

## BARRA DE PROGRESSO

Use esta barra de progresso para informar o usuário em CADA transição de etapa:

```
░░░░░░░░░░░░░░░░░░░░  5%  — Parâmetros confirmados
███░░░░░░░░░░░░░░░░░ 15%  — Pesquisa profunda em andamento...
██████░░░░░░░░░░░░░░ 30%  — Pesquisa concluída!
████████░░░░░░░░░░░░ 40%  — Análises especializadas em andamento...
█████████████░░░░░░░ 65%  — Análises concluídas!
██████████████░░░░░░ 70%  — Sintetizando relatório...
█████████████████░░░ 82%  — Relatório compilado!
██████████████████░░ 88%  — Formatando documento profissional...
██████████████████░░ 92%  — Revisão de qualidade senior...
███████████████████░ 95%  — Documento aprovado (nota X/100)!
████████████████████ 100% — Benchmarking completo!
```

**Nota**: Se o revisor reprovar (nota < 95), as etapas 5-6 se repetem até aprovação (máximo 3 rodadas).

**Exiba a barra correspondente ao informar cada transição.** Use exatamente este formato visual.

---

## ETAPA 0: Obter Data Atual

Obtenha a data atual para usar nos nomes de arquivo e timestamps do documento.

---

## ETAPA 1: Coleta de Parâmetros (Interativo)

Execute as seguintes perguntas usando `AskUserQuestion`:

### Pergunta 1: Concorrentes
**Pergunta**: Quais concorrentes você quer analisar?
**Header**: Concorrentes
**MultiSelect**: false
**Instrução**: Peça nomes e/ou URLs. Aceite de 1 a 5 concorrentes. Exemplo: "João Silva (joaosilva.com.br), Maria Consultora (instagram.com/mariaconsultora)"

### Pergunta 2: Seu Produto/Posicionamento
**Pergunta**: Me fale sobre seu produto ou oferta principal. Isso vai aparecer na coluna "Você" das tabelas comparativas.
**Header**: Seu Produto
**MultiSelect**: false
**Instrução**: Aceite resposta livre. Capture: nome do produto, preço (se tiver), canal principal, promessa.

### Pergunta 3: Nicho e Mercado
**Pergunta**: Qual é o seu nicho específico?
**Header**: Nicho
**MultiSelect**: true
**Options**:
- Marketing Digital — Tráfego, social media, ads
- Negócios e Empreendedorismo — Gestão, vendas, escala
- Finanças e Investimentos — Educação financeira, renda extra
- Saúde e Bem-estar — Fitness, nutrição, mental
- Relacionamentos — Pessoal, profissional, família
- Habilidades Profissionais — Carreira, liderança, comunicação
- Outro — Especifique no próximo campo

### Pergunta 4: Profundidade da Análise
**Pergunta**: Qual profundidade de análise você quer?
**Header**: Profundidade
**MultiSelect**: false
**Options**:
- Rápida — 1 concorrente, foco nas dimensões principais (~20 min)
- Completa — 2-5 concorrentes, todas as 7 camadas (~40 min)

### Confirmação Final
Exiba um resumo antes de executar:

```
## Confirmação da Análise

| Parâmetro | Valor |
|-----------|-------|
| Concorrentes | [lista] |
| Seu produto | [resumo] |
| Nicho | [nicho selecionado] |
| Profundidade | [escolha] |
| Output | ./docs/competitors/benchmark-[data].md + .pdf |

Posso iniciar a análise agora?
```

Após confirmação, exiba:
```
░░░░░░░░░░░░░░░░░░░░  5%  — Parâmetros confirmados ✓
```

---

## ETAPA 2: Pesquisa Profunda (NOVO — Deep Researcher)

**Instrução**: Esta é a etapa mais importante para qualidade dos dados. O `deep-researcher` coleta dados abrangentes ANTES dos especialistas.

Exiba ao usuário:
```
███░░░░░░░░░░░░░░░░░ 10%  — Iniciando pesquisa profunda sobre [N] concorrente(s)...
```

### Disparo do Deep Researcher

Chame o agente `deep-researcher` conforme definido em `.claude/agents/deep-researcher.md`:

**Instrução para o agente**: "Você é o `deep-researcher`. Pesquise profundamente os seguintes concorrentes: [lista com nomes e URLs]. Nicho: [nicho]. Execute no mínimo 10 buscas por concorrente. Produza um Dossiê de Pesquisa completo para cada um. Reporte o progresso após cada concorrente pesquisado."

**Durante a execução**: O deep-researcher reportará progresso por concorrente. Repasse essas atualizações ao usuário.

**Após conclusão**, exiba:
```
██████░░░░░░░░░░░░░░ 30%  — Pesquisa profunda concluída! Dados coletados para [N] concorrente(s) ✓
```

**Armazene o output completo** do deep-researcher — ele será passado para os 4 agentes especialistas.

---

## ETAPA 3: Análises Especializadas em Paralelo

Exiba ao usuário:
```
████████░░░░░░░░░░░░ 40%  — Executando 4 análises especializadas em paralelo...
```

**CRÍTICO**: Execute os 5 agentes EM PARALELO. Cada agente recebe:
1. Os parâmetros originais (concorrentes, nicho, produto do usuário)
2. **O Dossiê de Pesquisa do deep-researcher** como dados pré-coletados

### Disparo Paralelo (execute todos ao mesmo tempo)

**Agente 1 — Sales Funnel Strategist**
Instrução: "Analise o funil de vendas dos seguintes concorrentes: [lista]. Nicho: [nicho]. **Utilize os dados pré-coletados pelo deep-researcher como fonte primária**: [inserir dossiê]. Complemente com buscas adicionais apenas se necessário. Use o agente conforme `.claude/agents/sales-funnel-strategist.md`."

**Agente 2 — Metrics Analyst**
Instrução: "Colete métricas quantitativas dos seguintes concorrentes: [lista]. Nicho: [nicho]. **Utilize os dados pré-coletados pelo deep-researcher como fonte primária**: [inserir dossiê]. Complemente com buscas adicionais apenas se necessário. Use o agente conforme `.claude/agents/metrics-analyst.md`."

**Agente 3 — Content Analyst**
Instrução: "Analise a estratégia de conteúdo dos seguintes concorrentes: [lista]. Nicho: [nicho]. **Utilize os dados pré-coletados pelo deep-researcher como fonte primária**: [inserir dossiê]. Complemente com buscas adicionais apenas se necessário. Use o agente conforme `.claude/agents/content-analyst.md`."

**Agente 4 — Audience Specialist**
Instrução: "Analise a audiência e comunicação dos seguintes concorrentes: [lista]. Nicho: [nicho]. **Utilize os dados pré-coletados pelo deep-researcher como fonte primária**: [inserir dossiê]. Complemente com buscas adicionais apenas se necessário. Use o agente conforme `.claude/agents/audience-specialist.md`. **IMPORTANTE**: Detalhe ao máximo o ICP (demográfico + psicográfico + persona resumida) e a jornada do MQL (estágios de consciência, critérios de qualificação, funil de qualificação)."

**Agente 5 — Ads & Copy Analyst**
Instrução: "Analise os anúncios pagos e a copy dos seguintes concorrentes: [lista]. Nicho: [nicho]. **Utilize os dados pré-coletados pelo deep-researcher como fonte primária**: [inserir dossiê]. Verifique a Biblioteca de Anúncios Meta para cada concorrente. Analise copies de landing pages e páginas de venda. Use o agente conforme `.claude/agents/ads-copy-analyst.md`."

**Após conclusão dos 5 agentes**, exiba:
```
█████████████░░░░░░░ 65%  — 4 análises especializadas concluídas! ✓
```

---

## ETAPA 4: Validação Cruzada (NOVO — Confidence Aggregator)

Exiba ao usuário:
```
█████████████░░░░░░░ 68%  — Validando dados e detectando conflitos...
```

Chame o `confidence-aggregator`:

**Instrução**: "Você é o `confidence-aggregator`. Recebeu os relatórios dos 5 especialistas: [inserir relatórios]. Cruze os dados, identifique conflitos, calcule scores de confiança por concorrente e por dimensão. Produza o Mapa de Confiança conforme `.claude/agents/confidence-aggregator.md`."

**Após conclusão**, exiba:
```
██████████████░░░░░░ 72%  — Mapa de confiança gerado! [N] conflitos detectados ✓
```

---

## ETAPA 5: Síntese pelo Benchmarking Orchestrator

Exiba ao usuário:
```
██████████████░░░░░░ 75%  — Sintetizando análises e identificando oportunidades...
```

Chame o `benchmarking-orchestrator`:

**Instrução**: "Você é o `benchmarking-orchestrator`. Recebeu as seguintes análises dos 4 especialistas: [inserir análises]. O produto do usuário é: [produto/posicionamento]. Produza o conteúdo analítico do benchmarking seguindo `.claude/agents/benchmarking-orchestrator.md`. **NÃO salve o arquivo ainda** — apenas entregue o conteúdo bruto para o próximo agente formatar."

**Após conclusão**, exiba:
```
█████████████████░░░ 85%  — Relatório compilado! ✓
```

---

## ETAPA 6: Plano Tático (NOVO — Tactical Planner)

Exiba ao usuário:
```
█████████████████░░░ 83%  — Criando plano tatico de 30 dias...
```

Chame o `tactical-planner`:

**Instrução**: "Você é o `tactical-planner`. Recebeu as oportunidades priorizadas do orchestrator: [inserir oportunidades]. O produto do usuário é: [produto]. Converta em um Sprint de 30 Dias com ações concretas, semana a semana, conforme `.claude/agents/tactical-planner.md`."

**Após conclusão**, exiba:
```
██████████████████░░ 86%  — Plano tatico de 30 dias criado! ✓
```

---

## ETAPA 7: Design do Documento (Document Designer)

Exiba ao usuário:
```
██████████████████░░ 90%  — Formatando documento profissional...
```

Chame o `document-designer`:

**Instrução**: "Você é o `document-designer`. Recebeu o seguinte relatório bruto do orchestrator: [inserir conteúdo]. Data: [data]. Formate o documento seguindo `.claude/agents/document-designer.md`. Salve o markdown em `./docs/competitors/benchmark-[YYYY-MM-DD].md` e gere o PDF em `./docs/competitors/benchmark-[YYYY-MM-DD].pdf`."

**Após conclusão**, exiba:
```
███████████████████░ 95%  — Documento finalizado! ✓
```

---

## ETAPA 6: Revisão de Qualidade Senior (NOVO — Quality Reviewer)

Exiba ao usuário:
```
██████████████████░░ 92%  — Revisão de qualidade senior em andamento...
```

Chame o `quality-reviewer`:

**Instrução**: "Você é o `quality-reviewer`. Revise o seguinte documento de benchmarking: [inserir documento completo do designer]. Avalie nas 10 dimensões conforme `.claude/agents/quality-reviewer.md`. Entregue o scorecard com nota total e veredicto (APROVADO >= 95 ou REPROVADO < 95)."

### Se APROVADO (nota >= 95):

Exiba:
```
███████████████████░ 95%  — Documento aprovado! Nota: [X]/100 ✓
```

Prossiga para a ETAPA 7 (Entrega).

### Se REPROVADO (nota < 95):

Exiba ao usuário:
```
⚠️ Revisão: Nota [X]/100 — Documento precisa de ajustes. Rodada [N] de correção...
```

**LOOP DE QUALIDADE**: Envie as correções de volta para o `document-designer`:

**Instrução para o designer**: "O `quality-reviewer` reprovou o documento com nota [X]/100. Aqui estão as correções obrigatórias: [inserir lista de correções]. Corrija o documento e salve novamente em `./docs/competitors/benchmark-[data].md` e `.pdf`."

Após o designer corrigir, envie novamente para o `quality-reviewer` avaliar.

**Máximo 3 rodadas de revisão.** Se após 3 rodadas a nota ainda for < 95, aprove com a nota atual e informe ao usuário:
```
███████████████████░ 95%  — Documento aprovado com nota [X]/100 após [N] rodadas de revisão ✓
```

---

## ETAPA 7: Entrega

Exiba:
```
████████████████████ 100% — Benchmarking completo! 🎯
```

Após o documento ser salvo:

1. Confirme os arquivos: "Benchmarking salvo em:
   - `./docs/competitors/benchmark-[data].md`
   - `./docs/competitors/benchmark-[data].pdf`"
2. Apresente o **Sumário Executivo** diretamente na conversa
3. Apresente a **Visão Geral Rápida** (tabela resumo dos concorrentes)
4. Destaque a **Oportunidade #1** com o call-to-action mais imediato
5. Ofereça: "Quer aprofundar alguma das oportunidades identificadas ou analisar um concorrente adicional?"

---

## Delegação de Agentes

| Tarefa | Agente | Quando Chamar | Modelo |
|--------|--------|--------------|--------|
| Pesquisa profunda | `deep-researcher` | Etapa 2, sequencial (primeiro) | Sonnet |
| Análise de funil | `sales-funnel-strategist` | Etapa 3, paralelo | Sonnet |
| Coleta de métricas | `metrics-analyst` | Etapa 3, paralelo | Haiku |
| Análise de conteúdo | `content-analyst` | Etapa 3, paralelo | Sonnet |
| Análise de audiência/ICP/MQL | `audience-specialist` | Etapa 3, paralelo | Sonnet |
| Análise de anúncios e copy | `ads-copy-analyst` | Etapa 3, paralelo | Sonnet |
| Validação cruzada de dados | `confidence-aggregator` | Etapa 4, após especialistas | Sonnet |
| Síntese analítica | `benchmarking-orchestrator` | Etapa 5, após aggregator | Sonnet |
| Plano tático 30 dias | `tactical-planner` | Etapa 6, após orchestrator | Sonnet |
| Design do documento | `document-designer` | Etapa 5, após orchestrator | Sonnet |
| Revisão de qualidade | `quality-reviewer` | Etapa 6, loop com designer (nota >= 95) | Sonnet |

---

## Regras de Dados (OBRIGATÓRIO)

Siga `.claude/workflows/data-reliability-rules.md` se disponível. Caso contrário, aplique:
- **NUNCA** fabrique dados, métricas ou estruturas de funil
- Marque cada dado: ✅ VERIFICADO | 🔍 FONTE WEB | 📊 ESTIMADO | ⚠️ NÃO DISPONÍVEL
- Se dados não estão disponíveis publicamente, indique com ⚠️ e explique como coletar

---

## Checklist Pré-Entrega

- [ ] Deep researcher executou e produziu dossiês para todos os concorrentes
- [ ] Todos os 4 agentes especialistas executaram com dados pré-coletados
- [ ] Benchmarking orchestrator gerou o conteúdo analítico
- [ ] Document designer formatou e salvou .md e .pdf
- [ ] Barra de progresso exibida em cada transição de etapa
- [ ] Sumário Executivo apresentado na conversa
- [ ] Oportunidade #1 destacada com próximo passo claro
- [ ] Nenhum dado fabricado em nenhuma análise

---

## Exemplo de Uso

```
Usuário: /benchmark

Claude: [inicia coleta de parâmetros]
→ Pergunta 1: "Quais concorrentes quer analisar?"
→ Usuário: "Pedro Sobral e Natanael Oliveira"
→ [etc.]

░░░░░░░░░░░░░░░░░░░░  5% — Parâmetros confirmados ✓

███░░░░░░░░░░░░░░░░░ 10% — Pesquisa profunda iniciada...
📊 Pesquisa concluída: Pedro Sobral (1/2) — 12 buscas, 3 páginas analisadas
📊 Pesquisa concluída: Natanael Oliveira (2/2) — 11 buscas, 2 páginas analisadas

██████░░░░░░░░░░░░░░ 30% — Pesquisa concluída! ✓
████████░░░░░░░░░░░░ 40% — 4 análises em paralelo...
█████████████░░░░░░░ 65% — Análises concluídas! ✓
██████████████░░░░░░ 70% — Sintetizando relatório...
█████████████████░░░ 85% — Relatório compilado! ✓
██████████████████░░ 90% — Formatando documento...
███████████████████░ 95% — Documento finalizado! ✓
████████████████████ 100% — Benchmarking completo! 🎯

→ Apresenta Sumário Executivo + Oportunidade #1
→ Oferece próximos passos
```

---
name: competitive-benchmarking
version: "1.0.0"
brand: Benchmarking Competitivo BR
category: core
difficulty: intermediate
description: |
  Skill especializada em análise competitiva profunda para o mercado brasileiro de especialistas
  (infoprodutores, coaches, consultores). Carrega frameworks de análise de 7 camadas (funil,
  métricas, conteúdo, audiência) e metodologia de identificação de brechas de mercado.
  Exemplos: "analise meus concorrentes", "benchmarking do mercado", "onde posso me diferenciar".
triggers:
  - benchmarking
  - concorrente
  - concorrentes
  - análise de mercado
  - análise competitiva
  - diferenciação
  - brecha de mercado
  - engenharia reversa
  - inteligência competitiva
  - comparar com concorrente
prerequisites: []
related_skills:
  - marketing-fundamentals
  - content-strategy
  - marketing-psychology
agents:
  - deep-researcher
  - sales-funnel-strategist
  - metrics-analyst
  - content-analyst
  - audience-specialist
  - ads-copy-analyst
  - confidence-aggregator
  - benchmarking-orchestrator
  - tactical-planner
  - document-designer
  - quality-reviewer
mcp_integrations:
  - WebSearch (principal — busca pública)
  - WebFetch (leitura de páginas ao vivo)
success_metrics:
  - Documento de benchmarking gerado em < 30 min
  - Mínimo 3 oportunidades de diferenciação identificadas
  - Todas as tabelas com indicadores de fonte (✅/🔍/⚠️)
  - Documento legível em 10 minutos
output_schema:
  type: markdown_document
  location: "./docs/competitors/benchmark-[YYYY-MM-DD].md"
  sections:
    - Sumário Executivo
    - Comparação Lado a Lado (4 tabelas)
    - Análise de Lacunas
    - Oportunidades Priorizadas
    - Pontos de Paridade
    - Pontos de Atenção
    - Próximos Passos
    - Notas de Qualidade dos Dados
---

# Skill: Competitive Benchmarking

## Propósito

Esta skill equipa os agentes de benchmarking com:
1. **Framework de análise** — o que olhar em cada dimensão de um concorrente
2. **Metodologia de brechas** — como converter observações em oportunidades acionáveis
3. **Calibração BR** — referências e plataformas específicas do mercado brasileiro

## Carregamento de Contexto

Ao ativar esta skill, carregue nesta ordem:
1. `./skills/competitive-benchmarking/references/benchmarking-framework.md` — camadas de análise
2. `./skills/competitive-benchmarking/references/gap-analysis.md` — metodologia de brechas

## Regras de Dados (OBRIGATÓRIO)

- **NUNCA** fabrique métricas, tráfego, preços ou estruturas de funil
- Use `WebFetch` para dados de páginas ao vivo
- Use `WebSearch` para dados públicos (Similarweb, seguidores, reviews)
- Marque cada dado: ✅ VERIFICADO | 🔍 FONTE WEB | 📊 ESTIMADO | ⚠️ NÃO DISPONÍVEL
- Se um dado não está acessível publicamente: indique ⚠️ NÃO DISPONÍVEL e explique como coletar

## Contexto de Mercado BR

Plataformas relevantes para o ecossistema de especialistas:
- **Venda de cursos**: Hotmart, Kiwify, Eduzz, Monetizze
- **Canais principais**: Instagram, YouTube, WhatsApp, TikTok
- **Newsletter/Email**: RD Station, ActiveCampaign, MailChimp
- **Referência de escala**: seguidores, alunos declarados, faturamento anunciado
- **Preços típicos**: R$ 97–297 (entrada), R$ 497–1.997 (core), R$ 3k–20k (high ticket)

## Agentes Desta Skill

| Agente | Função | Modelo | Etapa |
|--------|---------|--------|-------|
| `deep-researcher` | Pesquisa profunda multi-query | Sonnet | 2 (primeiro) |
| `sales-funnel-strategist` | Engenharia reversa do funil | Sonnet | 3 (paralelo) |
| `metrics-analyst` | Coleta de dados quantitativos | Haiku | 3 (paralelo) |
| `content-analyst` | Análise de padrões de conteúdo | Sonnet | 3 (paralelo) |
| `audience-specialist` | Audiência, ICP detalhado e MQL | Sonnet | 3 (paralelo) |
| `ads-copy-analyst` | Anúncios pagos, copy e persuasão | Sonnet | 3 (paralelo) |
| `benchmarking-orchestrator` | Síntese analítica | Sonnet | 4 (após especialistas) |
| `document-designer` | Formatação e design do documento | Sonnet | 5 (após orchestrator) |
| `quality-reviewer` | Revisão senior com nota (>= 95 para aprovar) | Sonnet | 6 (loop com designer) |

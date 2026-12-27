# Escopo do projeto — Manutenção Preditiva para Equipamentos Rotativos

## 1. Problema

Indústrias de pequeno e médio porte operam, em geral, com manutenção corretiva ou preventiva por calendário. Resultado: paradas não planejadas, troca prematura de peças boas e nenhum dado para decidir. Equipamentos rotativos (bombas, misturadores, compressores, motores) anunciam a maioria das falhas com dias ou semanas de antecedência — vibração, temperatura e corrente mudam antes da quebra. Sem monitoramento, esse aviso é perdido.

## 2. Objetivo

Construir um sistema de monitoramento preditivo de baixo custo que:

1. colete vibração, temperatura e corrente de máquinas críticas;
2. aprenda o comportamento normal de cada máquina (baseline);
3. detecte desvios e classifique a falha provável;
4. estime a vida útil restante (RUL) para planejar a intervenção;
5. traduza tudo em linguagem de gestão: risco, custo evitado e prazo.

## 3. Escopo funcional

### 3.1 Coleta
- Nó sensor por máquina: acelerômetro (vibração), sensor de temperatura e pinça de corrente não invasiva.
- Processamento na borda: RMS, pico, fator de crista e espectro (FFT) calculados no dispositivo.
- Transporte via Wi-Fi/MQTT; instalação não invasiva (sem abrir a máquina, sem cortar cabos).

### 3.2 Análise
- Baseline estatístico por máquina e por regime de operação (média, desvio, percentis).
- Detecção de anomalias: z-score, EWMA e CUSUM sobre cada variável e sobre o score combinado.
- Score de saúde 0–100 por ativo, com faixas verde/amarelo/vermelho.
- Classificação de falha por assinatura: rolamento, desbalanceamento, desalinhamento, lubrificação, sobrecarga.
- RUL: distribuição de Weibull ajustada ao histórico + extrapolação da curva de degradação.

### 3.3 Ação
- Alerta com diagnóstico em linguagem humana e recomendação de inspeção.
- Sugestão de ordem de serviço com janela ideal de intervenção.
- Humano aprova qualquer ação; o sistema observa e recomenda, nunca comanda a máquina.

### 3.4 Gestão
- Painel multi-máquina com ranking de risco.
- Relatório semanal de saúde dos ativos.
- Indicadores: MTBF, MTTR, paradas evitadas, custo evitado, disponibilidade.

## 4. Fora de escopo (versão 1)

- Controle ou desligamento automático de máquinas.
- Integração com CLP/SCADA de controle (somente leitura de dados, quando houver).
- Análise de óleo, termografia e ultrassom (frentes futuras complementares).

## 5. Ganhos esperados para a empresa

| Ganho | Mecanismo | Ordem de grandeza |
|---|---|---|
| Menos paradas não planejadas | Falha detectada dias antes, intervenção planejada | −30% a −50% no 1º ano |
| Menor custo de manutenção | Troca no ponto certo, sem emergência nem troca prematura | −10% a −40% |
| Maior disponibilidade | Linha parada só em janela planejada | +2 a +8 p.p. de OEE |
| Estoque de peças otimizado | Compra programada pela RUL, não por emergência | −15% a −30% em sobressalentes |
| Segurança | Menos intervenção emergencial sob pressão | Qualitativo, relevante |
| Decisão com dados | Custo por máquina e por hora de parada visíveis | Gestão orientada a evidência |

## 6. Modelo econômico

- **Custo por ponto monitorado (protótipo):** ~R$ 265 em hardware + instalação.
- **Custo por ponto (industrial):** sensor IO-Link na faixa de R$ 1.500 + infraestrutura.
- **Custo de 1 hora de linha parada:** variável por planta; em linhas de processo contínuo, frequentemente supera o custo anual do monitoramento inteiro.
- **Payback típico:** 2–5 meses em ativos críticos, considerando uma única parada evitada.

## 7. Premissas e riscos

- Baseline exige 60–90 dias de operação normal para calibrar limiares.
- Qualidade do sinal depende de fixação correta do sensor (mancal, direção radial).
- Regimes de operação diferentes (carga, produto) exigem baselines separados.
- Falso positivo em excesso destrói a confiança; limiares conservadores no início.

## 8. Roadmap

1. **Fase 1 — Simulador e validação de algoritmos** (este repositório).
2. **Fase 2 — Bancada**: nó sensor real em motor de teste, coleta e baseline.
3. **Fase 3 — Piloto industrial**: 1–3 máquinas críticas, 90 dias, relatório de resultados.
4. **Fase 4 — Expansão**: demais ativos, integração com sistema de gestão, classificação com ML.
5. **Fase 5 — Produto**: monitoramento como serviço, cobrança por máquina/mês.

# Predictive Maintenance Simulator

Simulador profissional de manutenção preditiva para equipamentos industriais rotativos — bombas, misturadores, compressores e unidades hidráulicas.

O projeto modela degradação de rolamentos, desbalanceamento, desalinhamento, falha de lubrificação e sobrecarga, gerando séries temporais de **vibração, temperatura e corrente elétrica**, com detecção de anomalias, estimativa de vida útil restante (RUL) e análise econômica de estratégias de manutenção.

## Por que este projeto existe

Paradas não planejadas custam produção, prazo e reputação. Este simulador permite:

- testar estratégias de monitoramento antes de investir em sensores;
- treinar e validar algoritmos de detecção com falhas rotuladas;
- quantificar o retorno de um programa preditivo (ROI, payback, custo evitado);
- demonstrar, com dados, o valor de sair da manutenção corretiva para a preditiva.

![Simulação de desgaste de rolamento](docs/simulacao-desgaste-rolamento.png)

## Arquitetura

```
Sensores (ESP32 / industriais)
        │  vibração · temperatura · corrente
        ▼
Coleta e transporte (MQTT / HTTP)
        │
        ▼
Armazenamento de séries temporais (PostgreSQL / TimescaleDB)
        │
        ▼
Motor de análise
  ├─ baseline estatístico por máquina
  ├─ detecção de anomalias (z-score, EWMA, CUSUM)
  ├─ classificação de falha (assinatura espectral)
  └─ RUL (Weibull + degradação exponencial)
        │
        ▼
Alertas e ordens de serviço sugeridas (humano aprova)
```

## Módulos

| Módulo | Descrição |
|---|---|
| `src/predmaint/simulation.py` | Geração de séries temporais com falhas injetadas e ground truth |
| `src/predmaint/detection.py` | Baseline, EWMA, CUSUM e score de saúde 0–100 |
| `src/predmaint/rul.py` | Vida útil restante via Weibull e extrapolação de degradação |
| `src/predmaint/economics.py` | Custo de parada, custo evitado, ROI e payback |
| `web/index.html` | Painel interativo: simule falhas e veja a resposta do sistema |
| `docs/escopo.md` | Escopo completo, premissas e roadmap |
| `docs/modelo-fisico.md` | Fundamentos: vibração, temperatura, corrente e assinaturas de falha |

## Como rodar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python examples/run_simulation.py
python -m pytest tests/ -q
```

Painel: abra `web/index.html` no navegador.

## Cenários simulados

1. **Desgaste de rolamento** — vibração e temperatura sobem juntas ao longo de dias.
2. **Desbalanceamento** — vibração dominante em 1× RPM, temperatura estável.
3. **Desalinhamento** — vibração em 2× RPM com componente axial.
4. **Falha de lubrificação** — temperatura dispara antes da vibração.
5. **Sobrecarga** — corrente sobe, vibração moderada, risco térmico.

## Resultados típicos (simulação de referência)

- Detecção de desgaste de rolamento **7–14 dias** antes da falha funcional.
- Redução de paradas não planejadas de **30–50%** no primeiro ano.
- Payback do monitoramento por ponto em **2–5 meses** em linhas críticas.

> Valores de referência da literatura de manutenção preditiva e da simulação incluída; cada planta deve calibrar com seu baseline real.

## Roadmap

- [ ] FFT e envelope de aceleração para diagnóstico de rolamento (BPFO/BPFI)
- [ ] Modelo de classificação treinado (gradient boosting) sobre features espectrais
- [ ] Integração MQTT com ESP32 e sensores industriais IO-Link
- [ ] API REST + dashboard multi-máquina
- [ ] Relatório automático de saúde por ativo

## Licença

MIT.

# Modelo físico e assinaturas de falha

## Variáveis monitoradas
- **Vibração (mm/s RMS, ISO 10816/20816):** severidade mecânica. Faixas típicas para máquinas médias: <2,3 bom; 2,3–4,5 aceitável; 4,5–7,1 atenção; >7,1 crítico.
- **Temperatura do mancal (°C):** atrito e lubrificação. Subida sustentada acima do baseline indica desgaste ou falta de lubrificante.
- **Corrente do motor (A):** carga mecânica. Sobe com sobrecarga, desalinhamento e atrito crescente.

## Assinaturas
| Falha | Vibração | Temperatura | Corrente | Espectro |
|---|---|---|---|---|
| Desgaste de rolamento | ↑↑ | ↑ | ↑ leve | BPFO/BPFI + harmônicos |
| Desbalanceamento | ↑↑ | → | → | Pico em 1× RPM |
| Desalinhamento | ↑↑ | ↑ | ↑ | Pico em 2× RPM, axial |
| Falha de lubrificação | ↑ leve | ↑↑ | ↑ | Banda larga |
| Sobrecarga | ↑ | ↑ | ↑↑ | 1× RPM moderado |

## Degradação
Falhas de desgaste seguem progressão aproximadamente exponencial na fase final; a distribuição de Weibull (β>1) modela a taxa de falha crescente com a idade e sustenta a estimativa de RUL.

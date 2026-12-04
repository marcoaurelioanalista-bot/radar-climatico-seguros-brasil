# Radar Climático e Lacuna de Proteção de Seguros no Brasil (2026)

Análise visual e mapeamento geográfico baseados no estudo da **Confederação Nacional das Seguradoras (CNseg)** apresentado na COP 31 e detalhado no [Boletim Notícias do Seguro T3#28](http://www.youtube.com/watch?v=ZYa4E8VmVCk).

## Principais Indicadores (1º Semestre de 2026)

| Indicador | Dado Reportado | Impacto / Contexto |
| :--- | :--- | :--- |
| **Perdas Climáticas Totais** | **R$ 52 bilhões** | Supera todo o prejuízo registrado em 2025 |
| **Cobertura de Seguro** | **11%** (R$ 5,72 bi) | Lacuna de proteção (*protection gap*) de **89%** |
| **Projeção El Niño** | Pico em **Dezembro/2026** | Ainda não contabilizado nos R$ 52 bi iniciais |
| **Subvenção Seguro Rural** | **30%** (BR) vs. **60%** (EUA) | Nos EUA, 90% da área plantada possui cobertura |
| **Piloto Seguro Municipal** | 4 Capitais | Porto Alegre, Curitiba, Belo Horizonte e Recife |

## Cidades do Projeto Piloto Municipal (ICLEI + KfW + CNseg)

- **Porto Alegre (RS)** e **Curitiba (PR)** — Região Sul (alta incidência de temporais e inundações).
- **Belo Horizonte (MG)** — Região Sudeste (riscos hidrológicos e deslizamentos urbanos).
- **Recife (PE)** — Região Nordeste (vulnerabilidade costeira e chuvas intensas).
- **Modelo de subsídio (KfW):** 60% no 1º ano, 30% no 2º ano e 10% no 3º ano, com indenização direta à população vulnerável.

## Como gerar os gráficos e o mapa interativo

```bash
pip install plotly pandas
python gerar_visualizacoes.py

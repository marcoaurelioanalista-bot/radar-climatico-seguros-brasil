#### `gerar_visualizacoes.py` (Gera o Mapa das Regiões/Capitais e os Gráficos em HTML/PNG)

```python
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 1. Dados das Capitais Piloto e Regiões em Alerta (Fonte: CNseg / Boletim T3#28)
dados_mapa = pd.DataFrame([
    {
        "cidade": "Porto Alegre (RS)",
        "regiao": "Sul",
        "lat": -30.0346,
        "lon": -51.2177,
        "categoria": "Piloto Municipal + Alerta Severo Sul",
        "detalhe": "Integração ao piloto ICLEI/KfW e forte impacto de temporais no RS/SC",
        "tamanho": 24,
    },
    {
        "cidade": "Curitiba (PR)",
        "regiao": "Sul",
        "lat": -25.4284,
        "lon": -49.2733,
        "categoria": "Piloto Municipal (ICLEI/KfW/CNseg)",
        "detalhe": "Apólice municipal humanitária com subsídio regressivo (60%/30%/10%)",
        "tamanho": 20,
    },
    {
        "cidade": "Belo Horizonte (MG)",
        "regiao": "Sudeste",
        "lat": -19.9167,
        "lon": -43.9345,
        "categoria": "Piloto Municipal (ICLEI/KfW/CNseg)",
        "detalhe": "Modelagem preditiva de riscos futuros e proteção a vulneráveis",
        "tamanho": 20,
    },
    {
        "cidade": "Recife (PE)",
        "regiao": "Nordeste",
        "lat": -8.0476,
        "lon": -34.8770,
        "categoria": "Piloto Municipal (ICLEI/KfW/CNseg)",
        "detalhe": "Foco em resiliência urbana e indenização direta pós-desastre",
        "tamanho": 20,
    },
    {
        "cidade": "Santa Catarina (Região Afetada)",
        "regiao": "Sul",
        "lat": -27.2423,
        "lon": -50.2189,
        "categoria": "Foco de Temporais (El Niño)",
        "detalhe": "Milhares de casas danificadas e dezenas de municípios afetados",
        "tamanho": 22,
    },
])

# Mapa Geográfico do Brasil
fig_mapa = go.Figure()

for cat, cor in [
    ("Piloto Municipal + Alerta Severo Sul", "#d90429"),
    ("Foco de Temporais (El Niño)", "#f77f00"),
    ("Piloto Municipal (ICLEI/KfW/CNseg)", "#0077b6"),
]:
    df_sub = dados_mapa[dados_mapa["categoria"] == cat]
    fig_mapa.add_trace(
        go.Scattergeo(
            lon=df_sub["lon"],
            lat=df_sub["lat"],
            text=df_sub["cidade"] + "<br>" + df_sub["detalhe"],
            name=cat,
            mode="markers+text",
            textposition="top center",
            marker=dict(size=df_sub["tamanho"], color=cor, line=dict(width=1.5, color="white")),
        )
    )

fig_mapa.update_geos(
    scope="south america",
    center=dict(lat=-15.5, lon=-52.0),
    projection_scale=2.3,
    showland=True,
    landcolor="#f4f4f6",
    showcountries=True,
    countrycolor="#adb5bd",
    showsubunits=True,
    subunitcolor="#ced4da",
)

fig_mapa.update_layout(
    title="Mapa de Risco Climático (El Niño) e Capitais Piloto de Seguro Municipal — Brasil 2026",
    legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
    margin=dict(l=10, r=10, t=60, b=40),
)
fig_mapa.write_html("mapa_el_nino_seguros_brasil.html")

# 2. Painel Comparativo de Gráficos (Protection Gap, Subvenção Rural e Piloto KfW)
fig_graficos = make_subplots(
    rows=1,
    cols=3,
    subplot_titles=(
        "Perdas 1º Sem/2026 (R$ 52 bi)",
        "Subvenção Seguro Rural (%)",
        "Subsídio Piloto Municipal (KfW)",
    ),
)

# Gráfico 1: Lacuna de Proteção
fig_graficos.add_trace(
    go.Bar(
        x=["Segurado", "Sem Seguro"],
        y=[11, 89],
        text=["11% (R$ 5,72 bi)", "89% (R$ 46,28 bi)"],
        textposition="auto",
        marker_color=["#2a9d8f", "#e63946"],
        showlegend=False,
    ),
    row=1,
    col=1,
)

# Gráfico 2: Subvenção Rural
fig_graficos.add_trace(
    go.Bar(
        x=["Brasil", "EUA"],
        y=[30, 60],
        text=["30%", "60%"],
        textposition="auto",
        marker_color=["#f4a261", "#1d3557"],
        showlegend=False,
    ),
    row=1,
    col=2,
)

# Gráfico 3: Subsídio Regressivo KfW
fig_graficos.add_trace(
    go.Bar(
        x=["Ano 1", "Ano 2", "Ano 3"],
        y=[60, 30, 10],
        text=["60%", "30%", "10%"],
        textposition="auto",
        marker_color=["#0077b6", "#00b4d8", "#90e0ef"],
        showlegend=False,
    ),
    row=1,
    col=3,
)

fig_graficos.update_yaxes(range=[0, 100], ticksuffix="%")
fig_graficos.update_layout(
    title_text="Indicadores de Risco Climático e Seguros no Brasil (Fonte: CNseg / COP 31)",
    height=480,
)
fig_graficos.write_html("graficos_cnseg_2026.html")
print("Arquivos HTML gerados com sucesso!")

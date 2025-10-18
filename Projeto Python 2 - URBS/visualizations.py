import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

class TransportVisualizations:
    
    def __init__(self):
        self.colors = {
            'AMARELA': '#FFD700',
            'LARANJA': '#FF8C00',
            'VERMELHA': '#FF0000',
            'PRATA': '#C0C0C0',
            'VERDE': '#008000',
            'MADRUGUEIRO': '#4B0082',
            'TURISMO': '#FF69B4'
        }
    
    def create_linhas_category_chart(self, linhas_df):
        if linhas_df is None or linhas_df.empty:
            return None
        
        categorias = linhas_df['CATEGORIA_SERVICO'].value_counts()
        
        grafico = px.pie(
            values=categorias.values,
            names=categorias.index,
            title="Distribuição de Linhas por Categoria de Serviço",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        
        grafico.update_traces(textposition='inside', textinfo='percent+label')
        grafico.update_layout(height=500)
        
        return grafico
    
    def create_linhas_color_chart(self, linhas_df):
        if linhas_df is None or linhas_df.empty:
            return None
        
        cores = linhas_df['NOME_COR'].value_counts()
        
        barras = px.bar(
            x=cores.index,
            y=cores.values,
            title="Distribuição de Linhas por Cor",
            color=cores.index,
            color_discrete_map=self.colors
        )
        
        barras.update_layout(
            xaxis_title="Cor da Linha",
            yaxis_title="Quantidade de Linhas",
            height=400
        )
        
        return barras
    
    def create_hourly_distribution_chart(self, hourly_data):
        if hourly_data is None or hourly_data.empty:
            return None
        
        linha_tempo = px.line(
            x=hourly_data.index,
            y=hourly_data.values,
            title="Distribuição de Passagens por Hora do Dia",
            markers=True
        )
        
        linha_tempo.update_layout(
            xaxis_title="Hora do Dia",
            yaxis_title="Número de Passagens",
            height=400,
            xaxis=dict(
                tickmode='array',
                tickvals=list(range(len(hourly_data.index))),
                ticktext=hourly_data.index,
                tickangle=45
            )
        )
        
        return linha_tempo
    
    def create_period_distribution_chart(self, period_data):
        if period_data is None or period_data.empty:
            return None
        
        grafico_periodo = px.bar(
            x=period_data.index,
            y=period_data['total_passagens'],
            title="Distribuição de Passagens por Período do Dia",
            color=period_data.index,
            color_discrete_sequence=px.colors.qualitative.Set1
        )
        
        grafico_periodo.update_layout(
            xaxis_title="Período",
            yaxis_title="Total de Passagens",
            height=400
        )
        
        return grafico_periodo
    
    def create_top_linhas_chart(self, top_linhas):
        if top_linhas is None or top_linhas.empty:
            return None
        
        top_barras = px.bar(
            x=top_linhas.values,
            y=top_linhas.index,
            orientation='h',
            title="Top 10 Linhas Mais Frequentes",
            color=top_linhas.values,
            color_continuous_scale='viridis'
        )
        
        top_barras.update_layout(
            xaxis_title="Número de Passagens",
            yaxis_title="Código da Linha",
            height=500
        )
        
        return top_barras
    
    def create_cartao_analysis_chart(self, linhas_df):
        if linhas_df is None or linhas_df.empty:
            return None
        
        cartao_obrigatorio = linhas_df['SOMENTE_CARTAO'].value_counts()
        
        pizza_cartao = px.pie(
            values=cartao_obrigatorio.values,
            names=cartao_obrigatorio.index,
            title="Linhas com Cartão Obrigatório",
            color_discrete_sequence=['#FF6B6B', '#4ECDC4']
        )
        
        pizza_cartao.update_traces(textposition='inside', textinfo='percent+label')
        pizza_cartao.update_layout(height=400)
        
        return pizza_cartao
    
    def create_pontos_tipo_chart(self, pontos_df):
        if pontos_df is None or pontos_df.empty:
            return None
        
        tipos_ponto = pontos_df['TIPO'].value_counts()
        
        pizza_tipos = px.pie(
            values=tipos_ponto.values,
            names=tipos_ponto.index,
            title="Distribuição de Pontos por Tipo",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        
        pizza_tipos.update_traces(textposition='inside', textinfo='percent+label')
        pizza_tipos.update_layout(height=400)
        
        return pizza_tipos
    
    def create_pontos_sentido_chart(self, pontos_df):
        if pontos_df is None or pontos_df.empty:
            return None
        
        sentidos = pontos_df['SENTIDO'].value_counts().head(15)
        
        barras_sentido = px.bar(
            x=sentidos.values,
            y=sentidos.index,
            orientation='h',
            title="Top 15 Sentidos Mais Frequentes",
            color=sentidos.values,
            color_continuous_scale='plasma'
        )
        
        barras_sentido.update_layout(
            xaxis_title="Quantidade de Pontos",
            yaxis_title="Sentido",
            height=600
        )
        
        return barras_sentido
    
    def create_shape_coordenadas_chart(self, shape_df):
        if shape_df is None or shape_df.empty:
            return None
        
        coordenadas_linha = shape_df.groupby('COD').size().sort_values(ascending=False).head(20)
        
        barras_coord = px.bar(
            x=coordenadas_linha.index,
            y=coordenadas_linha.values,
            title="Top 20 Linhas com Mais Coordenadas",
            color=coordenadas_linha.values,
            color_continuous_scale='viridis'
        )
        
        barras_coord.update_layout(
            xaxis_title="Código da Linha",
            yaxis_title="Número de Coordenadas",
            height=400
        )
        
        return barras_coord
    
    def create_trechos_extensao_chart(self, trechos_df):
        if trechos_df is None or trechos_df.empty:
            return None
        
        extensoes = trechos_df['EXTENSAO_TRECHO_A_ATE_B'].dropna()
        extensoes_limpas = extensoes[extensoes < extensoes.quantile(0.95)]
        
        histograma = px.histogram(
            extensoes_limpas,
            title="Distribuição de Extensões dos Trechos (km)",
            nbins=30,
            color_discrete_sequence=['#FF6B6B']
        )
        
        histograma.update_layout(
            xaxis_title="Extensão (km)",
            yaxis_title="Frequência",
            height=400
        )
        
        return histograma
    
    def create_trechos_empresa_chart(self, trechos_df):
        if trechos_df is None or trechos_df.empty:
            return None
        
        empresas = trechos_df['NOME_EMPRESA'].value_counts().head(15)
        
        barras_empresa = px.bar(
            x=empresas.values,
            y=empresas.index,
            orientation='h',
            title="Top 15 Empresas por Número de Trechos",
            color=empresas.values,
            color_continuous_scale='plasma'
        )
        
        barras_empresa.update_layout(
            xaxis_title="Número de Trechos",
            yaxis_title="Empresa",
            height=600
        )
        
        return barras_empresa
    
    def create_tabela_linha_dia_chart(self, tabela_linha_df):
        if tabela_linha_df is None or tabela_linha_df.empty:
            return None
        
        mapa_dias = {
            1: 'Segunda',
            2: 'Terça',
            3: 'Quarta',
            4: 'Quinta',
            5: 'Sexta',
            6: 'Sábado',
            7: 'Domingo'
        }
        
        tabela_linha_df['DIA_NOME'] = tabela_linha_df['DIA'].map(mapa_dias)
        contagem_dias = tabela_linha_df['DIA_NOME'].value_counts()
        
        dados_plot = pd.DataFrame({
            'Dia': contagem_dias.index,
            'Quantidade': contagem_dias.values
        })
        
        barras_dias = px.bar(
            dados_plot,
            x='Dia',
            y='Quantidade',
            title="Horários por Dia da Semana",
            color='Quantidade',
            color_continuous_scale='viridis'
        )
        
        barras_dias.update_layout(
            xaxis_title="Dia da Semana",
            yaxis_title="Número de Horários",
            height=400
        )
        
        return barras_dias
    
    def create_summary_metrics(self, linhas_summary, veiculos_summary):
        if linhas_summary is None and veiculos_summary is None:
            return None
        
        metricas = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Total de Linhas', 'Total de Registros', 'Linhas Únicas', 'Veículos Únicos'),
            specs=[[{"type": "indicator"}, {"type": "indicator"}],
                   [{"type": "indicator"}, {"type": "indicator"}]]
        )
        
        if linhas_summary:
            metricas.add_trace(
                go.Indicator(
                    mode="number",
                    value=linhas_summary.get('total_linhas', 0),
                    title={"text": "Linhas"},
                    domain={'row': 0, 'column': 0}
                ),
                row=1, col=1
            )
        
        if veiculos_summary:
            metricas.add_trace(
                go.Indicator(
                    mode="number",
                    value=veiculos_summary.get('total_registros', 0),
                    title={"text": "Registros"},
                    domain={'row': 0, 'column': 1}
                ),
                row=1, col=2
            )
            
            metricas.add_trace(
                go.Indicator(
                    mode="number",
                    value=veiculos_summary.get('linhas_unicas', 0),
                    title={"text": "Linhas Únicas"},
                    domain={'row': 1, 'column': 0}
                ),
                row=2, col=1
            )
            
            metricas.add_trace(
                go.Indicator(
                    mode="number",
                    value=veiculos_summary.get('veiculos_unicos', 0),
                    title={"text": "Veículos Únicos"},
                    domain={'row': 1, 'column': 1}
                ),
                row=2, col=2
            )
        
        metricas.update_layout(height=400, showlegend=False)
        
        return metricas
    
    def create_heatmap_hourly(self, veiculos_df):
        if veiculos_df is None or veiculos_df.empty:
            return None
        
        dados_hora_linha = veiculos_df.groupby(['COD_LINHA', 'HORA']).size().unstack(fill_value=0)
        
        #formatar a hora
        dados_hora_linha.columns = [f"{hora:02d}:00" for hora in dados_hora_linha.columns]
        
        linhas_principais = veiculos_df['COD_LINHA'].value_counts().head(20).index
        dados_hora_linha = dados_hora_linha.loc[linhas_principais]
        
        mapa_calor = px.imshow(
            dados_hora_linha,
            title="Distribuição Horária por Linha (Top 20)",
            aspect="auto",
            color_continuous_scale='viridis'
        )
        
        mapa_calor.update_layout(
            xaxis_title="Hora do Dia",
            yaxis_title="Código da Linha",
            height=500
        )
        
        return mapa_calor 
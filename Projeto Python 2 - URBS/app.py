import streamlit as st
import pandas as pd
import plotly.express as px
from data_processor import TransportDataProcessor
from visualizations import TransportVisualizations
import time

st.set_page_config(
    page_title="Dashboard Transporte Coletivo",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Dashboard de Análise de Transporte Coletivo")
st.markdown("---")

@st.cache_data
def load_data():
    processador = TransportDataProcessor()
    
    resumo = processador.load_all_data(veiculos_sample_size=50000)
    
    dados_linhas = processador.linhas_df
    dados_veiculos = processador.veiculos_df
    dados_pontos = processador.pontos_df
    dados_shape = processador.shape_linha_df
    dados_tabela = processador.tabela_linha_df
    dados_trechos = processador.trechos_itinerarios_df
    
    return processador, dados_linhas, dados_veiculos, dados_pontos, dados_shape, dados_tabela, dados_trechos, resumo

with st.spinner("Carregando dados..."):
    processador, dados_linhas, dados_veiculos, dados_pontos, dados_shape, dados_tabela, dados_trechos, resumo = load_data()

st.sidebar.header("Filtros e Configurações")

tipo_analise = st.sidebar.selectbox(
    "Tipo de Análise",
    ["Visão Geral", "Análise de Linhas", "Análise de Veículos", "Análise de Pontos", "Análise de Shape", "Análise de Trechos", "Análise de Itinerários"]
)

visualizacoes = TransportVisualizations()
if tipo_analise == "Visão Geral":
    st.header("Visão Geral do Sistema")
    
    st.subheader("Resumo dos Dados Carregados")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total de Linhas", resumo['linhas'])
        st.metric("Total de Pontos", resumo['pontos'])
    
    with col2:
        st.metric("Coordenadas de Shape", resumo['shape'])
        st.metric("Horários de Linhas", resumo['tabela_linha'])
    
    with col3:
        st.metric("Trechos de Itinerários", resumo['trechos'])
        st.metric("Registros de Veículos", resumo['veiculos'])
    
    st.subheader("Métricas das Linhas")
    col1, col2, col3, col4 = st.columns(4)
    
    if dados_linhas is not None:
        with col1:
            st.metric("Total de Linhas", len(dados_linhas))
        
        with col2:
            st.metric("Categorias de Serviço", dados_linhas['CATEGORIA_SERVICO'].nunique())
        
        with col3:
            st.metric("Cores de Linhas", dados_linhas['NOME_COR'].nunique())
        
        with col4:
            cartao_obrigatorio = len(dados_linhas[dados_linhas['SOMENTE_CARTAO'] == 'Sim'])
            st.metric("Linhas com Cartão Obrigatório", cartao_obrigatorio)
    
    if dados_pontos is not None:
        st.subheader("Métricas dos Pontos de Parada")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Pontos", len(dados_pontos))
        
        with col2:
            st.metric("Linhas Únicas", dados_pontos['COD'].nunique())
        
        with col3:
            st.metric("Tipos de Ponto", dados_pontos['TIPO'].nunique())
        
        with col4:
            st.metric("Sentidos Únicos", dados_pontos['SENTIDO'].nunique())
    
    col1, col2 = st.columns(2)
    
    with col1:
        if dados_linhas is not None:
            grafico_categoria = visualizacoes.create_linhas_category_chart(dados_linhas)
            if grafico_categoria:
                st.plotly_chart(grafico_categoria, use_container_width=True)
    
    with col2:
        if dados_linhas is not None:
            grafico_cor = visualizacoes.create_linhas_color_chart(dados_linhas)
            if grafico_cor:
                st.plotly_chart(grafico_cor, use_container_width=True)
    
    if dados_linhas is not None:
        grafico_cartao = visualizacoes.create_cartao_analysis_chart(dados_linhas)
        if grafico_cartao:
            st.plotly_chart(grafico_cartao, use_container_width=True)

elif tipo_analise == "Análise de Linhas":
    st.header("Análise de Linhas")
    

    if dados_linhas is not None:
        categorias = ["Todas"] + list(dados_linhas['CATEGORIA_SERVICO'].unique())
        categoria_selecionada = st.sidebar.selectbox("Categoria de Serviço", categorias)
    
    if dados_linhas is not None:
        if categoria_selecionada != "Todas":
            dados_filtrados = dados_linhas[dados_linhas['CATEGORIA_SERVICO'] == categoria_selecionada]
        else:
            dados_filtrados = dados_linhas
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Linhas na Categoria", len(dados_filtrados))
        
        with col2:
            st.metric("Cores Únicas", dados_filtrados['NOME_COR'].nunique())
        
        with col3:
            cartao_count = len(dados_filtrados[dados_filtrados['SOMENTE_CARTAO'] == 'Sim'])
            st.metric("Com Cartão Obrigatório", cartao_count)
        
        st.subheader("Lista de Linhas")
        tabela_exibicao = dados_filtrados[['COD', 'NOME', 'CATEGORIA_SERVICO', 'NOME_COR', 'SOMENTE_CARTAO']].copy()
        tabela_exibicao.columns = ['Código', 'Nome', 'Categoria', 'Cor', 'Cartão Obrigatório']
        st.dataframe(tabela_exibicao, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            grafico_categoria = visualizacoes.create_linhas_category_chart(dados_filtrados)
            if grafico_categoria:
                st.plotly_chart(grafico_categoria, use_container_width=True)
        
        with col2:
            grafico_cor = visualizacoes.create_linhas_color_chart(dados_filtrados)
            if grafico_cor:
                st.plotly_chart(grafico_cor, use_container_width=True)

elif tipo_analise == "Análise de Veículos":
    st.header("Análise de Veículos")
    
    if dados_veiculos is not None and not dados_veiculos.empty:
        dados_filtrados = dados_veiculos
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Passagens", len(dados_filtrados))
        
        with col2:
            st.metric("Linhas Ativas", dados_filtrados['COD_LINHA'].nunique())
        
        with col3:
            st.metric("Veículos Únicos", dados_filtrados['VEICULO'].nunique())
        
        with col4:
            st.metric("Horas Únicas", dados_filtrados['HORA'].nunique())
        
        st.subheader("Top 10 Linhas Mais Frequentes")
        top_linhas = processador.get_top_linhas(10)
        if top_linhas is not None:
            grafico_top = visualizacoes.create_top_linhas_chart(top_linhas)
            if grafico_top:
                st.plotly_chart(grafico_top, use_container_width=True)
        
        st.subheader("Distribuição por Período")
        dados_periodo = processador.get_veiculos_by_period()
        if dados_periodo is not None:
            grafico_periodo = visualizacoes.create_period_distribution_chart(dados_periodo)
            if grafico_periodo:
                st.plotly_chart(grafico_periodo, use_container_width=True)
        
        st.subheader("Heatmap: Distribuição Horária por Linha")
        mapa_calor = visualizacoes.create_heatmap_hourly(dados_filtrados)
        if mapa_calor:
            st.plotly_chart(mapa_calor, use_container_width=True)

elif tipo_analise == "Análise de Pontos":
    st.header("Análise de Pontos de Parada")
    
    if dados_pontos is not None:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Pontos", len(dados_pontos))
        
        with col2:
            st.metric("Linhas Únicas", dados_pontos['COD'].nunique())
        
        with col3:
            st.metric("Tipos de Ponto", dados_pontos['TIPO'].nunique())
        
        with col4:
            st.metric("Sentidos Únicos", dados_pontos['SENTIDO'].nunique())
        
        st.subheader("Distribuição por Tipo de Ponto")
        grafico_tipo = visualizacoes.create_pontos_tipo_chart(dados_pontos)
        if grafico_tipo:
            st.plotly_chart(grafico_tipo, use_container_width=True)
        
        st.subheader("Top 15 Sentidos Mais Frequentes")
        grafico_sentido = visualizacoes.create_pontos_sentido_chart(dados_pontos)
        if grafico_sentido:
            st.plotly_chart(grafico_sentido, use_container_width=True)
        
        st.subheader("Distribuição Geográfica dos Pontos")
        pontos_validos = dados_pontos.dropna(subset=['LAT', 'LON'])
        if len(pontos_validos) > 0:
            mapa_pontos = px.scatter_mapbox(
                pontos_validos.sample(n=min(1000, len(pontos_validos))),
                lat='LAT',
                lon='LON',
                hover_data=['NOME', 'TIPO', 'SENTIDO'],
                title="Mapa dos Pontos de Parada (Amostra de 1000 pontos)"
            )
            mapa_pontos.update_layout(mapbox_style="open-street-map")
            st.plotly_chart(mapa_pontos, use_container_width=True)

elif tipo_analise == "Análise de Shape":
    st.header("Análise de Shape das Linhas")
    
    if dados_shape is not None:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total de Coordenadas", len(dados_shape))
        
        with col2:
            st.metric("Linhas Únicas", dados_shape['COD'].nunique())
        
        with col3:
            st.metric("Shapes Únicos", dados_shape['SHP'].nunique())
        
        st.subheader("Coordenadas por Linha")
        grafico_coord = visualizacoes.create_shape_coordenadas_chart(dados_shape)
        if grafico_coord:
            st.plotly_chart(grafico_coord, use_container_width=True)
        
        st.subheader("Visualização Geográfica dos Shapes")
        shape_validos = dados_shape.dropna(subset=['LAT', 'LON'])
        if len(shape_validos) > 0:
            amostra_shape = shape_validos.sample(n=min(5000, len(shape_validos)))
            mapa_shape = px.scatter_mapbox(
                amostra_shape,
                lat='LAT',
                lon='LON',
                color='COD',
                hover_data=['COD', 'SHP'],
                title="Mapa dos Shapes (Amostra de 5000 coordenadas)"
            )
            mapa_shape.update_layout(mapbox_style="open-street-map")
            st.plotly_chart(mapa_shape, use_container_width=True)

elif tipo_analise == "Análise de Trechos":
    st.header("Análise de Trechos de Itinerários")
    
    if dados_trechos is not None:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Trechos", len(dados_trechos))
        
        with col2:
            st.metric("Linhas Únicas", dados_trechos['COD_LINHA'].nunique())
        
        with col3:
            st.metric("Empresas Únicas", dados_trechos['NOME_EMPRESA'].nunique())
        
        with col4:
            extensao_media = dados_trechos['EXTENSAO_TRECHO_A_ATE_B'].mean()
            st.metric("Extensão Média (km)", f"{extensao_media:.2f}")
        
        st.subheader("Distribuição de Extensões dos Trechos")
        grafico_extensao = visualizacoes.create_trechos_extensao_chart(dados_trechos)
        if grafico_extensao:
            st.plotly_chart(grafico_extensao, use_container_width=True)
        
        st.subheader("Distribuição por Empresa")
        grafico_empresa = visualizacoes.create_trechos_empresa_chart(dados_trechos)
        if grafico_empresa:
            st.plotly_chart(grafico_empresa, use_container_width=True)
        
        st.subheader("Estatísticas Detalhadas")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Extensões por Empresa")
            extensao_empresa = dados_trechos.groupby('NOME_EMPRESA')['EXTENSAO_TRECHO_A_ATE_B'].agg(['mean', 'count']).sort_values('count', ascending=False).head(10)
            extensao_empresa.columns = ['Extensão Média (km)', 'Número de Trechos']
            st.dataframe(extensao_empresa, use_container_width=True)
        
        with col2:
            st.subheader("Top Trechos Mais Longos")
            top_trechos = dados_trechos.nlargest(10, 'EXTENSAO_TRECHO_A_ATE_B')[['COD_LINHA', 'NOME_LINHA', 'NOME_EMPRESA', 'EXTENSAO_TRECHO_A_ATE_B']]
            top_trechos.columns = ['Código', 'Nome da Linha', 'Empresa', 'Extensão (km)']
            st.dataframe(top_trechos, use_container_width=True)

elif tipo_analise == "Análise de Itinerários":
    st.header("Análise de Itinerários")
    
    if dados_veiculos is not None and not dados_veiculos.empty:
        periodos = ["Todos"] + list(dados_veiculos['PERIODO'].unique())
        periodo_selecionado = st.sidebar.selectbox("Período do Dia", periodos)
    
    if dados_veiculos is not None and not dados_veiculos.empty:
        if periodo_selecionado != "Todos":
            dados_filtrados = dados_veiculos[dados_veiculos['PERIODO'] == periodo_selecionado]
        else:
            dados_filtrados = dados_veiculos
        

        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Passagens", len(dados_filtrados))
        
        with col2:
            st.metric("Linhas Ativas", dados_filtrados['COD_LINHA'].nunique())
        
        with col3:
            st.metric("Veículos Únicos", dados_filtrados['VEICULO'].nunique())
        
        with col4:
            st.metric("Horas Únicas", dados_filtrados['HORA'].nunique())
        
        st.subheader("Distribuição de Passagens por Hora")

        if periodo_selecionado != "Todos":
            dados_hora = dados_filtrados['HORA'].value_counts().sort_index()
            dados_hora.index = [f"{hora:02d}:00" for hora in dados_hora.index]
        else:
            dados_hora = processador.get_hourly_distribution()
        
        if dados_hora is not None:
            grafico_hora = visualizacoes.create_hourly_distribution_chart(dados_hora)
            if grafico_hora:
                st.plotly_chart(grafico_hora, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Distribuição por Período")

            if periodo_selecionado != "Todos":
                dados_periodo = dados_filtrados.groupby('PERIODO').agg({
                    'COD_LINHA': 'count',
                    'VEICULO': 'nunique'
                }).rename(columns={'COD_LINHA': 'total_passagens', 'VEICULO': 'veiculos_unicos'})
            else:
                dados_periodo = processador.get_veiculos_by_period()
            
            if dados_periodo is not None:
                grafico_periodo = visualizacoes.create_period_distribution_chart(dados_periodo)
                if grafico_periodo:
                    st.plotly_chart(grafico_periodo, use_container_width=True)
        
        with col2:
            st.subheader("Estatísticas por Período")
            if dados_periodo is not None:
                st.dataframe(dados_periodo, use_container_width=True)
        
        st.subheader("Análise Detalhada por Hora")

        estatisticas_hora = dados_filtrados.groupby('HORA').agg(
            total_passagens=('COD_LINHA', 'count'),
            veiculos_unicos=('VEICULO', 'nunique'),
            linhas_unicas=('COD_LINHA', 'nunique')
        )
        estatisticas_hora.columns = ['Total Passagens', 'Veículos Únicos', 'Linhas Únicas']
        
        estatisticas_hora.index = [f"{hora:02d}:00" for hora in estatisticas_hora.index]
        
        st.dataframe(estatisticas_hora, use_container_width=True)
    
    if dados_tabela is not None:
        st.subheader("Análise da Tabela de Horários")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total de Horários", len(dados_tabela))
            st.metric("Linhas Únicas", dados_tabela['COD'].nunique())
        
        with col2:
            st.metric("Pontos Únicos", dados_tabela['PONTO'].nunique())
            st.metric("Dias Únicos", dados_tabela['DIA'].nunique())
        


# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <b>Jefferson Costa, Ricardo Cesar Ramos e Jacqueline Koas Stang</b>
    </div>
    """,
    unsafe_allow_html=True
) 

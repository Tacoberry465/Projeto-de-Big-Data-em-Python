# Dashboard de Análise de Transporte Coletivo

Este projeto é um dashboard interativo para análise de dados de transporte coletivo, desenvolvido com Streamlit e Python.

* Observação: Este projeto foi feito com Python v3.10

## Como Executar o Projeto

### Pré-requisitos

- Recomendado - Python 3.10 [Python 3.10 - DOWNLOAD](https://www.python.org/downloads/release/python-3100/)


### Instalação

1. **Clone ou baixe o projeto** para sua máquina local

2. **Navegue até a pasta do projeto**:
   ```bash
   cd DashboardTransporteColetivo
   ```

3. **Crie um ambiente virtual** (recomendado - também opcional):
   ```bash
   py -3.10 -m venv venv
   ```

4. **Ativar o ambiente virtual**:
   
     ```bash
     venv\Scripts\activate

5. **Instalar as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

### Execução

1. **Execute o aplicativo**:
   ```bash
   streamlit run app.py
   ```

— **Acesse o dashboard**.
  

### Funcionalidades

O dashboard oferece análises de:
- **Visão Geral**: Resumo geral do sistema
- **Análise de Linhas**: Distribuição por categoria, cor e cartão obrigatório
- **Análise de Veículos**: Frequência de passagens e distribuição temporal
- **Análise de Pontos**: Pontos de parada e distribuição geográfica
- **Análise de Shape**: Coordenadas e traçados das linhas
- **Análise de Trechos**: Extensões e empresas operadoras
- **Análise de Itinerários**: Horários e frequências


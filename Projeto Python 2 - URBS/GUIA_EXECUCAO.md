Pré-requisitos

1. Python
Versão usada no projeto: Python 3.10  (em ambiente virtual)

Instalação e Configuração

P-1: Preparar o Ambiente

Opcional - Usando Ambiente Virtual 
Criar ambiente virtual:
python -m venv venv

Ativar ambiente virtual:
venv\Scripts\activate


-----------
P-2: Instalar Dependências
Instalar as bibliotecas:
pip install -r requirements.txt

P-3: Verificar Estrutura de Arquivos

Veja se a pasta "dados" tem os arquivos abaixo:
2025_08_24_linhasjson.json
2025_08_24_pontosLinhajson.json
2025_08_24_shapeLinhajson.json
2025_08_24_tabelaLinhajson.json
2025_08_24_tabelaVeiculojson.json
2025_08_27_tabelaVeiculojson.json
2025_08_24_trechosItinerariosjson.json

----------

Execução do Projeto

Executar o painel dashboard:
streamlit run app.py

FOI USADO 
----------------------
- Python 3.10
- Streamlit 
- Pandas 
- Plotly 
- NumPy 
- JSON


OBS pessoal (Jefferson):

No desktop com python 3.13, após configuração do ambiente meu usar:

1) .\.venv\Scripts\Activate.ps1

2) streamlit run app.py

no terminal
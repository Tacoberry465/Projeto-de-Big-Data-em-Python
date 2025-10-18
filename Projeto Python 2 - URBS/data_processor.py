import pandas as pd
import json
import os
from datetime import datetime, time
import numpy as np

class TransportDataProcessor:
    #classe p/ processar dados de transporte coletivo
    
    def __init__(self, data_folder="dados"):
        self.data_folder = data_folder
        self.linhas_df = None
        self.veiculos_df = None
        self.tabela_linha_df = None
        self.pontos_df = None
        self.shape_linha_df = None
        self.trechos_itinerarios_df = None
        
    def load_linhas_data(self):
        #carrega dados das linhas de onibus
        try:
            with open(os.path.join(self.data_folder, "2025_08_24_linhasjson.json"), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.linhas_df = pd.DataFrame(data)
            
            self.linhas_df['SOMENTE_CARTAO'] = self.linhas_df['SOMENTE_CARTAO'].map({'S': 'Sim', 'N': 'Não'})
            
            return self.linhas_df
            
        except Exception as e:
            print(f"Erro ao carregar dados das linhas: {e}")
            return None
    
    def load_pontos_data(self):
        #carrega dados dos pontos de parada
        try:
            with open(os.path.join(self.data_folder, "2025_08_24_pontosLinhajson.json"), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.pontos_df = pd.DataFrame(data)
            
            #convter pra float
            self.pontos_df['LAT'] = pd.to_numeric(self.pontos_df['LAT'].str.replace(',', '.'), errors='coerce')
            self.pontos_df['LON'] = pd.to_numeric(self.pontos_df['LON'].str.replace(',', '.'), errors='coerce')
            
            return self.pontos_df
            
        except Exception as e:
            print(f"Erro ao carregar dados dos pontos: {e}")
            return None
    
    def load_shape_data(self):
        #carrega dados do shape das linhas
        try:
            with open(os.path.join(self.data_folder, "2025_08_24_shapeLinhajson.json"), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.shape_linha_df = pd.DataFrame(data)
            
            self.shape_linha_df['LAT'] = pd.to_numeric(self.shape_linha_df['LAT'].str.replace(',', '.'), errors='coerce')
            self.shape_linha_df['LON'] = pd.to_numeric(self.shape_linha_df['LON'].str.replace(',', '.'), errors='coerce')
            
            return self.shape_linha_df
            
        except Exception as e:
            print(f"Erro ao carregar dados do shape: {e}")
            return None
    
    def load_tabela_linha_data(self):
        #carrega dados da tabela de horarios das linhas
        try:
            with open(os.path.join(self.data_folder, "2025_08_24_tabelaLinhajson.json"), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.tabela_linha_df = pd.DataFrame(data)
            
            self.tabela_linha_df['HORARIO'] = pd.to_datetime(self.tabela_linha_df['HORA'], format='%H:%M', errors='coerce')
            self.tabela_linha_df['HORA_NUM'] = self.tabela_linha_df['HORARIO'].dt.hour
            
            return self.tabela_linha_df
            
        except Exception as e:
            print(f"Erro ao carregar dados da tabela de linhas: {e}")
            return None
    
    def load_trechos_itinerarios_data(self):
        #carrega dados dos trechos de intinerarios
        try:
            with open(os.path.join(self.data_folder, "2025_08_24_trechosItinerariosjson.json"), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.trechos_itinerarios_df = pd.DataFrame(data)
            

            self.trechos_itinerarios_df['EXTENSAO_TRECHO_A_ATE_B'] = pd.to_numeric(
                self.trechos_itinerarios_df['EXTENSAO_TRECHO_A_ATE_B'].str.replace(',', '.'), 
                errors='coerce'
            )
            
            return self.trechos_itinerarios_df
            
        except Exception as e:
            print(f"Erro ao carregar dados dos trechos de itinerários: {e}")
            return None
    
    def load_veiculos_data(self, sample_size=None):
        #carrega dados dos veiculos
        try:
            veiculos_files = [
                "2025_08_27_tabelaVeiculojson.json" # 34009 registros
               # "2025_08_24_tabelaVeiculojson.json" # 17109 registros
            ]
            
            for file_name in veiculos_files:
                file_path = os.path.join(self.data_folder, file_name)
                if os.path.exists(file_path):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    self.veiculos_df = pd.DataFrame(data)
                    
                    # processamento dos dadso
                    if not self.veiculos_df.empty:
                        self.veiculos_df['HORARIO'] = pd.to_datetime(self.veiculos_df['HORARIO'], format='%H:%M', errors='coerce')
                        self.veiculos_df['HORA'] = self.veiculos_df['HORARIO'].dt.hour
                        self.veiculos_df['PERIODO'] = self.veiculos_df['HORA'].apply(self._classify_period)
                        
                        #aplica a amostra se for especificado
                        if sample_size and len(self.veiculos_df) > sample_size:
                            self.veiculos_df = self.veiculos_df.sample(n=sample_size, random_state=42)
                    
                    print(f"Carregados {len(self.veiculos_df)} registros de veículos do arquivo {file_name}")
                    return self.veiculos_df
            
            print("Nenhum arquivo de veículos encontrado")
            return None
                
        except Exception as e:
            print(f"Erro ao carregar dados de veículos: {e}")
            return None
    
    def load_all_data(self, veiculos_sample_size=None):
        print("Carregando todos os dados...")
        
        # carrega cada tipo de dado
        linhas = self.load_linhas_data()
        pontos = self.load_pontos_data()
        shape = self.load_shape_data()
        tabela_linha = self.load_tabela_linha_data()
        trechos = self.load_trechos_itinerarios_data()
        veiculos = self.load_veiculos_data(sample_size=veiculos_sample_size)
        
        # resumo do carregamento
        summary = {
            'linhas': len(linhas) if linhas is not None else 0,
            'pontos': len(pontos) if pontos is not None else 0,
            'shape': len(shape) if shape is not None else 0,
            'tabela_linha': len(tabela_linha) if tabela_linha is not None else 0,
            'trechos': len(trechos) if trechos is not None else 0,
            'veiculos': len(veiculos) if veiculos is not None else 0
        }
        
        print("Resumo do carregamento:")
        for key, value in summary.items():
            print(f"  {key}: {value:,} registros")
        
        return summary
    
    def _classify_period(self, hour):
        #classifica o periodo do dia baseado na hora
        if 5 <= hour < 12:
            return 'Manhã'
        elif 12 <= hour < 18:
            return 'Tarde'
        elif 18 <= hour < 23:
            return 'Noite'
        else:
            return 'Madrugada'
    
    def get_linhas_summary(self):
        #retorna resumo estatistico das linhas
        if self.linhas_df is None:
            self.load_linhas_data()
        
        if self.linhas_df is not None:
            resumo = {
                'total_linhas': len(self.linhas_df),
                'categorias': self.linhas_df['CATEGORIA_SERVICO'].value_counts().to_dict(),
                'cores': self.linhas_df['NOME_COR'].value_counts().to_dict(),
                'cartao_obrigatorio': self.linhas_df['SOMENTE_CARTAO'].value_counts().to_dict()
            }
            return resumo
        return None
    
    def get_pontos_summary(self):
        #retorna resumo estatistico dos pontos
        if self.pontos_df is None:
            self.load_pontos_data()
        
        if self.pontos_df is not None:
            resumo_pontos = {
                'total_pontos': len(self.pontos_df),
                'linhas_unicas': self.pontos_df['COD'].nunique(),
                'tipos_ponto': self.pontos_df['TIPO'].value_counts().to_dict(),
                'sentidos': self.pontos_df['SENTIDO'].value_counts().head(10).to_dict()
            }
            return resumo_pontos
        return None
    
    def get_shape_summary(self):
        #retorna resumo estatistico do shape
        if self.shape_linha_df is None:
            self.load_shape_data()
        
        if self.shape_linha_df is not None:
            resumo_shape = {
                'total_coordenadas': len(self.shape_linha_df),
                'linhas_unicas': self.shape_linha_df['COD'].nunique(),
                'shapes_unicos': self.shape_linha_df['SHP'].nunique()
            }
            return resumo_shape
        return None
    
    def get_veiculos_summary(self):
        #retorna resumo estatistico dos veiculos
        if self.veiculos_df is None:
            self.load_veiculos_data()
        
        if self.veiculos_df is not None and not self.veiculos_df.empty:
            resumo_veiculos = {
                'total_registros': len(self.veiculos_df),
                'linhas_unicas': self.veiculos_df['COD_LINHA'].nunique(),
                'veiculos_unicos': self.veiculos_df['VEICULO'].nunique(),
                'periodos': self.veiculos_df['PERIODO'].value_counts().to_dict(),
                'horas_pico': self.veiculos_df['HORA'].value_counts().head(5).to_dict()
            }
            return resumo_veiculos
        return None
    
    def get_linhas_by_category(self):
        #retorna agrupado por categoria
        if self.linhas_df is None:
            self.load_linhas_data()
        
        if self.linhas_df is not None:
            return self.linhas_df.groupby('CATEGORIA_SERVICO').agg({
                'COD': 'count',
                'NOME': lambda x: list(x)[:5]  #puxa as 5 primeira linha
            }).rename(columns={'COD': 'quantidade'})
        return None
    
    def get_veiculos_by_period(self):
        #retorna os veiculo agrupados por periodo
        if self.veiculos_df is None:
            self.load_veiculos_data()
        
        if self.veiculos_df is not None and not self.veiculos_df.empty:
            return self.veiculos_df.groupby('PERIODO').agg({
                'COD_LINHA': 'count',
                'VEICULO': 'nunique'
            }).rename(columns={'COD_LINHA': 'total_passagens', 'VEICULO': 'veiculos_unicos'})
        return None
    
    def get_top_linhas(self, top_n=10):
        #retorna as linhas mais frequentes
        if self.veiculos_df is None:
            self.load_veiculos_data()
        
        if self.veiculos_df is not None and not self.veiculos_df.empty:
            return self.veiculos_df['COD_LINHA'].value_counts().head(top_n)
        return None
    
    def get_hourly_distribution(self):
        #retorna distribuição por hora do dia
        if self.veiculos_df is None:
            self.load_veiculos_data()
        
        if self.veiculos_df is not None and not self.veiculos_df.empty:
            distribuicao_hora = self.veiculos_df['HORA'].value_counts().sort_index()
            # formata as horas no formato hh:00
            distribuicao_hora.index = [f"{hora:02d}:00" for hora in distribuicao_hora.index]
            return distribuicao_hora
        return None
    
    def get_pontos_by_linha(self, cod_linha):
        #retorna pontos de uma linha especifica
        if self.pontos_df is None:
            self.load_pontos_data()
        
        if self.pontos_df is not None:
            return self.pontos_df[self.pontos_df['COD'] == cod_linha].sort_values('SEQ')
        return None
    
    def get_shape_by_linha(self, cod_linha):
        if self.shape_linha_df is None:
            self.load_shape_data()
        
        if self.shape_linha_df is not None:
            return self.shape_linha_df[self.shape_linha_df['COD'] == cod_linha]
        return None 
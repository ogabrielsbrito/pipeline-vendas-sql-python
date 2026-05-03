import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import sys
import io

# Força o terminal a aceitar qualquer caractere sem travar o programa
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='cp1252', errors='replace')

# --- CONFIGURAÇÃO ---
USUARIO = 'postgres'
SENHA = '061300'
HOST = 'localhost'
PORTA = '5432'
BANCO = 'vendas.kpi'

def gerar_relatorio_kpis():
    try:
        # 1. Conexão (Observe o recuo/espaço aqui antes do conexao_url)
        conexao_url = f'postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}'
        engine = create_engine(conexao_url)
        
        # ... (todas as outras linhas também precisam desse espaço)
        
        # 2. Extração com JOIN para buscar o preço na tabela de produtos
        query = """
        SELECT v.quantidade, p.preco 
        FROM vendas v
        JOIN produtos p ON v.id_produto = p.id
        """
        
        df = pd.read_sql(query, engine)
        print("Conexao estabelecida.")

       # 3. Cálculos com Numpy
        df['faturamento'] = df['quantidade'] * df['preco']
        faturamentos = df['faturamento'].values
        
        total = np.sum(faturamentos)
        media = np.mean(faturamentos)

        print("\n--- RESULTADOS ---")
        print(f"Faturamento Total: {total}")
        print(f"Ticket Medio: {media}")

        # 4. Exportação
        df.to_csv('vendas_consolidadas.csv', index=False)
        print("\nArquivo CSV gerado com sucesso.")

    except Exception as e:
        # A linha abaixo também precisa de um recuo em relação ao except
        print(f"Erro detalhado: {str(e).encode('ascii', 'ignore')}")

if __name__ == "__main__":
    gerar_relatorio_kpis()
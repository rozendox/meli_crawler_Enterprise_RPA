import duckdb
import os
import pandas as pd

class MarketEngine:
    """
    Responsabilidade: Consultar o Data Lake via SQL.
    Não se preocupa com formatação visual.
    """
    def __init__(self, lake_path="data/lake"):
        self.con = duckdb.connect(database=':memory:')
        
        # Mapeia todos os arquivos Parquet como uma tabela única
        parquet_pattern = os.path.join(lake_path, "*.parquet")
        
        # Verifica se existem arquivos antes de tentar criar a view
        if not os.path.exists(lake_path) or not os.listdir(lake_path):
            raise FileNotFoundError(f"Nenhum arquivo encontrado em {lake_path}")

        self.con.execute(f"""
            CREATE OR REPLACE VIEW v_notebooks AS 
            SELECT * FROM read_parquet('{parquet_pattern}');
        """)

    def get_market_overview(self) -> pd.DataFrame:
        return self.con.execute("""
            SELECT 
                COUNT(*) as total_produtos,
                ROUND(AVG(preco_final), 2) as preco_medio,
                MIN(preco_final) as preco_minimo,
                MAX(preco_final) as preco_maximo,
                ROUND(AVG(sentimento_titulo), 3) as sentimento_medio
            FROM v_notebooks
            WHERE preco_final > 100
        """).df()

    def get_opportunities(self) -> pd.DataFrame:
        """Busca produtos com bom sentimento e preço abaixo da média"""
        return self.con.execute("""
            WITH stats AS (
                SELECT AVG(preco_final) as media_mercado FROM v_notebooks WHERE preco_final > 100
            )
            SELECT 
                titulo, 
                preco_final, 
                sentimento_titulo 
            FROM v_notebooks, stats
            WHERE 
                preco_final > 500 
                AND preco_final < stats.media_mercado
                AND sentimento_titulo > 0.2
            ORDER BY sentimento_titulo DESC, preco_final ASC
            LIMIT 10;
        """).df()

    def get_segmentation(self) -> pd.DataFrame:
        """Segmenta por faixa de preço"""
        return self.con.execute("""
            SELECT 
                CASE 
                    WHEN preco_final < 1500 THEN 'A - Entrada (< 1.5k)'
                    WHEN preco_final BETWEEN 1500 AND 3500 THEN 'B - Intermediário (1.5k-3.5k)'
                    WHEN preco_final BETWEEN 3500 AND 7000 THEN 'C - Avançado (3.5k-7k)'
                    ELSE 'D - Premium (> 7k)'
                END as categoria,
                COUNT(*) as qtd,
                ROUND(AVG(sentimento_titulo), 3) as sentimento_medio,
                ROUND(MIN(preco_final), 2) as inicio_faixa
            FROM v_notebooks
            WHERE preco_final > 100
            GROUP BY 1
            ORDER BY 1;
        """).df()

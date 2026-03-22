"""
Arquivo de configuração do Scrapy.
Controla o comportamento do robô, delays, headers e a ordem dos pipelines.
"""

import warnings
from scrapy.exceptions import ScrapyDeprecationWarning
warnings.filterwarnings("ignore", category=ScrapyDeprecationWarning)

BOT_NAME = 'meli_lakehouse'

SPIDER_MODULES = ['src.spiders']
NEWSPIDER_MODULE = 'src.spiders'

# --- Polidez e Segurança ---
ROBOTSTXT_OBEY = False  # Setar True se quiser respeitar estritamente
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'

# --- Controle de Concorrência e Throttle ---
CONCURRENT_REQUESTS = 8  # Evita sobrecarregar a memória
DOWNLOAD_DELAY = 2.5     # Média de 2.5s entre requisições (Evita Ban)
RANDOMIZE_DOWNLOAD_DELAY = True

# --- Pipelines Modulares (ETL) ---
# A ordem é definida pelos números (menor executa primeiro)
ITEM_PIPELINES = {
   'src.pipelines.cleaning.PriceCleaningPipeline': 100,
   'src.pipelines.enrichment.SentimentAnalysisPipeline': 200,
   'src.pipelines.metadata.MetadataPipeline': 300,
   'src.pipelines.storage.ParquetStoragePipeline': 900,
}

# Configuração de Log
LOG_LEVEL = 'INFO'  # Reduz ruído no terminal

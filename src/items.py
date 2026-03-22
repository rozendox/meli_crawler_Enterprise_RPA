import scrapy

class ProductItem(scrapy.Item):
    """
    DTO (Data Transfer Object) que representa um Produto extraído.
    Define o contrato de dados que trafega entre o Spider e os Pipelines.
    """
    # Dados Brutos (Raw)
    titulo = scrapy.Field()
    preco_reais = scrapy.Field()
    preco_centavos = scrapy.Field()
    url_produto = scrapy.Field()
    
    # Dados Processados/Calculados (Output)
    preco_final = scrapy.Field()      # Float gerado pelo CleaningPipeline
    sentimento_titulo = scrapy.Field() # Float gerado pelo EnrichmentPipeline
    
    # Metadados (Audit)
    data_extracao = scrapy.Field()
    spider_version = scrapy.Field()
    source = scrapy.Field()

import scrapy
from src.items import ProductItem


class MercadoLivreSpider(scrapy.Spider):
    name = "meli"
    # Ajuste na URL para evitar alguns redirects 301
    base_url = 'https://lista.mercadolivre.com.br/informatica/portateis/notebooks'

    def start_requests(self):
        """
        Docstring for start_requests
        
        :param self: Description
        """
        # Página 1
        yield scrapy.Request(url=self.base_url, callback=self.parse)
        
        # Páginas 2 até 20 (Vamos reduzir para 20 para testar rápido primeiro)
        # O ML usa steps de 50 (1, 51, 101...)
        for i in range(1, 20):
            offset = (i * 50) + 1
            url_paginada = f"{self.base_url}_Desde_{offset}_NoIndex_True"
            yield scrapy.Request(url=url_paginada, callback=self.parse)


    def parse(self, response):
        """
        Docstring for parse
        
        :param self: Description
        :param response: Description
        """
        self.logger.info(f" ANALYSING THIS URL: {response.url}")

        # --- ESTRATÉGIA MULTI-LAYOUT ---
        # O ML tem 3 layouts possíveis. Tentamos todos.
        
        # 1. Layout Novo (2024/2025 - Poly Components)
        produtos = response.css('div.poly-card')
        
        # 2. Layout Grid Antigo
        if not produtos:
            produtos = response.css('li.ui-search-layout__item')
            
        # 3. Layout Lista Simples
        if not produtos:
            produtos = response.css('div.andes-card')

        count = 0
        
        for prod in produtos:
            item = ProductItem()
            
            # --- TÍTULO (Tentativa em cascata) ---
            titulo = prod.css('a.poly-component__title::text').get() # Novo
            if not titulo:
                titulo = prod.css('h2.poly-box::text').get() # Novo variação
            if not titulo:
                titulo = prod.css('h2.ui-search-item__title::text').get() # Antigo
            
            if not titulo:
                continue

            item['titulo'] = titulo
            item['url_produto'] = prod.css('a::attr(href)').get()
            
            # --- PREÇO (Tentativa em cascata) ---
            # Tenta achar o container de preço ATUAL (ignora o "de/por")
            
            # Layout Novo (Poly)
            price_container = prod.css('div.poly-price__current')
            if price_container:
                item['preco_reais'] = price_container.css('span.andes-money-amount__fraction::text').get()
                item['preco_centavos'] = price_container.css('span.andes-money-amount__cents::text').get()
            
            # Layout Antigo
            else:
                price_container = prod.css('div.ui-search-price__second-line')
                if price_container:
                    item['preco_reais'] = price_container.css('span.andes-money-amount__fraction::text').get()
                    item['preco_centavos'] = price_container.css('span.andes-money-amount__cents::text').get()
                else:
                    # Última tentativa (pega o primeiro preço que aparecer)
                    item['preco_reais'] = prod.css('span.andes-money-amount__fraction::text').get()
                    item['preco_centavos'] = '00'

            count += 1
            yield item

        self.logger.info(f"EXTRATED @@- {count} ITEMS FROM THIS PAGE.")

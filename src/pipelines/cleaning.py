class PriceCleaningPipeline:
    """
    Responsabilidade Única (SRP): Sanitização e Tipagem de Dados.
    Converte strings de preço (com pontos e nulos) em float puro.
    """
    
    def process_item(self, item, spider):
        """
        Recebe o item bruto, limpa os campos de preço e remove colunas temporárias.
        """
        reais = item.get('preco_reais')
        centavos = item.get('preco_centavos')

        # Tratamento de nulos e remoção de separador de milhar (1.000 -> 1000)
        reais_clean = reais.replace('.', '') if reais else '0'
        centavos_clean = centavos if centavos else '0'

        try:
            item['preco_final'] = float(f"{reais_clean}.{centavos_clean}")
        except ValueError:
            spider.logger.error(f"Erro de conversão de preço: {reais},{centavos}")
            item['preco_final'] = 0.0

        # Remove campos sujos que não devem ir para o Lake
        item.pop('preco_reais', None)
        item.pop('preco_centavos', None)

        return item

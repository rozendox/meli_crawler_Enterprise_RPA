from textblob import TextBlob

class SentimentAnalysisPipeline:
    """
    Responsabilidade Única (SRP): Enriquecimento de Dados via NLP.
    Adiciona inteligência ao dado sem se preocupar com limpeza ou armazenamento.
    """

    def process_item(self, item, spider):
        """
        Calcula a polaridade do título do produto (-1.0 a +1.0).
        """
        titulo = item.get('titulo', '')
        
        if titulo:
            # TextBlob realiza análise de sentimento simples
            analysis = TextBlob(titulo)
            item['sentimento_titulo'] = round(analysis.sentiment.polarity, 4)
        else:
            item['sentimento_titulo'] = 0.0
            
        return item

from datetime import datetime

class MetadataPipeline:
    """
    Responsabilidade Única (SRP): Auditoria e Rastreabilidade.
    Carimba o registro com data, hora e versão do extrator.
    """

    def process_item(self, item, spider):
        item['data_extracao'] = datetime.now().isoformat()
        item['spider_version'] = '1.0.0'
        item['source'] = spider.name
        return item

import pandas as pd
import os
from datetime import datetime

class ParquetStoragePipeline:
    """
    Responsabilidade Única (SRP): Persistência em Disco (I/O).
    Gerencia um buffer em memória e salva arquivos Parquet particionados.
    """

    def __init__(self):
        self.buffer = []
        self.batch_size = 100  # Quantidade de itens antes de salvar um arquivo
        self.batch_count = 0
        self.lake_path = os.path.join("data", "lake")
        
        # Garante que a pasta de destino exista
        os.makedirs(self.lake_path, exist_ok=True)

    def process_item(self, item, spider):
        """Acumula itens no buffer e dispara o salvamento se atingir o limite."""
        self.buffer.append(dict(item))
        
        if len(self.buffer) >= self.batch_size:
            self._flush_to_disk(spider)
            
        return item

    def _flush_to_disk(self, spider):
        """Método interno que efetivamente escreve o DataFrame em Parquet."""
        if not self.buffer:
            return
            
        df = pd.DataFrame(self.buffer)
        
        # Gera nome de arquivo único com timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"batch_{self.batch_count:04d}_{timestamp}.parquet"
        full_path = os.path.join(self.lake_path, filename)
        
        try:
            # Engine pyarrow é mais rápida e estável
            df.to_parquet(full_path, index=False, engine='pyarrow')
            spider.logger.info(f"💾 [STORAGE] Batch {self.batch_count} salvo: {len(df)} registros em {filename}")
        except Exception as e:
            spider.logger.error(f"❌ Falha crítica ao salvar parquet: {e}")
        
        # Limpa memória
        self.buffer = []
        self.batch_count += 1

    def close_spider(self, spider):
        """
        Hook do Scrapy chamado quando o crawler encerra.
        Garante que os itens restantes no buffer sejam salvos.
        """
        spider.logger.info("Processo de encerramento iniciado. Salvando dados remanescentes...")
        self._flush_to_disk(spider)

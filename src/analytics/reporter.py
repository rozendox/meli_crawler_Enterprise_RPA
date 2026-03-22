from tabulate import tabulate
import pandas as pd
from src.analytics.engine import MarketEngine

class TerminalRerporter:
    def __init__(self):
        try:
            self.engine = MarketEngine()
        except FileNotFoundError:
            print(" Erro: EMPYT DATA LAKE. RUY MELI FIRST.")
            self.engine = None

    def _print_section(self, df: pd.DataFrame, title: str):
        print(f"\n{'='*60}")
        print(f" {title.upper()}")
        print(f"{'='*60}")
        if df.empty:
            print(" NO DATA FOUND IN THIS VISIONM.")
        else:
            print(tabulate(df, headers='keys', tablefmt='fancy_grid', showindex=False))
        print("\n")

    def generate_full_report(self):
        if not self.engine:
            return

        print("\n GENERATING RESULTS WAIT...\n")

        # 1. Visão Geral
        overview = self.engine.get_market_overview()
        self._print_section(overview, "exec resume")

        # 2. Segmentação
        segmentation = self.engine.get_segmentation()
        self._print_section(segmentation, "dist per segment")

        # 3. Oportunidades
        opps = self.engine.get_opportunities()
        self._print_section(opps, "TOP 10s (COST x BENEFIT)")

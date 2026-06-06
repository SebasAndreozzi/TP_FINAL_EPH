from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

class EPHBase:

    def __init__(self):
        self.ruta_csv = BASE_DIR / "datos" / "EPH_GBA_GranSantaFe_Indicadores.csv"

    def base(self):
        return pd.read_csv(
            self.ruta_csv,
            low_memory=False
        )

    def columnas(self, columnas):
        return pd.read_csv(
            self.ruta_csv,
            usecols=columnas,
            low_memory=False
        )
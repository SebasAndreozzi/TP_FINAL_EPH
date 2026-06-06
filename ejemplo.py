from base_eph import EPHBase
from indicadores_eph import COLUMNAS_INGRESOS

eph_base = EPHBase()

#Por si necesitan la base entera
df = eph_base.base()

#Sino traen solo las columnas que necesitan
df_ingresos = eph_base.columnas(COLUMNAS_INGRESOS)
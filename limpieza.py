import pandas as pd


def cargar_datos(ruta):
    df = pd.read_excel(ruta)
    return df


def convertir_fechas(df):
    df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])
    return df


def calcular_eficiencia(df):
    df['eficiencia_tratamiento'] = (
        (df['DBO_entrada_mg_L'] - df['DBO_salida_mg_L'])
        / df['DBO_entrada_mg_L']
    ) * 100
    return df
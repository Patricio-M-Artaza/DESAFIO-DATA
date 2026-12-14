import pandas as pd

df_empresas = pd.read_csv("data/empresas.csv", dtype=str)

print(df_empresas.shape)

columnas_esperadas = ["domain", "name", "province_code", "sector", "employees", 
                      "has_security_team", "is_synthetic", "mail_provider", 
                      "competitor", "segment", "is_target", "purchase_probability", 
                      "recommended_plan", "arr_potential_eur", "expected_value_eur", "top_reasons", "sales_tip",
]

columnas_csv = list(df_empresas.columns)

columnas_faltantes = set(columnas_esperadas) - set(columnas_csv)
if columnas_faltantes:
    raise ValueError(f"Faltan columnas obligatorias: {columnas_faltantes}")

columnas_sobrantes = set(columnas_csv) - set(columnas_esperadas)
if columnas_sobrantes:
    raise ValueError(f"Sobran la/s columna/s: {columnas_sobrantes}")

dominios_limpios = df_empresas["domain"].str.strip().str.lower()

dominios_vacios = (dominios_limpios.isna()) | (dominios_limpios == "")
print("Dominios vacios: ", dominios_vacios.sum())

dominios_repetidos = dominios_limpios.duplicated(keep = False)
print("Dominios repetidos: ", dominios_repetidos.sum())

provincias_validas = []
for i in range(1, 53):
    provincias_validas.append(f"{i:02d}")
print("Codigo de provincias validas: ", len(provincias_validas))

provincias_invalidas = ~df_empresas["province_code"].isin(provincias_validas)
print("Provincias invalidas: ", provincias_invalidas.sum())

empleados_num = pd.to_numeric(df_empresas["employees"], errors = "coerce")
print(empleados_num.head())

empleados_erroneos = (empleados_num.isna()) | (empleados_num < 0)
print("Empleados erroneos: ", empleados_erroneos.sum())

probabilidad_num = pd.to_numeric(df_empresas["purchase_probability"], errors = "coerce")
probabilidad_con_error = (probabilidad_num < 0) | (probabilidad_num > 1) | (probabilidad_num.isna())
print("Probabilidades con error: ", probabilidad_con_error.sum())

arr_num = pd.to_numeric(df_empresas["arr_potential_eur"], errors = "coerce")
arr_con_error = (arr_num.isna()) | (arr_num < 0)
print("Ingresos anuales con error: ", arr_con_error.sum())

valor_esperado_num = pd.to_numeric(df_empresas["expected_value_eur"], errors = "coerce")
valor_esperado_con_error = (valor_esperado_num.isna()) | (valor_esperado_num < 0)
print("Valor esperado con error: ", valor_esperado_con_error.sum())


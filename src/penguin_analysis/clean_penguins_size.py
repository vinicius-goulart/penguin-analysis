# clean_penguins_size.py

import pandas as pd
from pathlib import Path

# ... (Mantenha as constantes num_cols_clean e INVALID_SEX_VALUES) ...
num_cols_clean = [
    "culmen_length_mm",
    "culmen_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

INVALID_SEX_VALUES = [".", "", " ", "-", "NA", "NAN"]

def load_raw_data(filename: str = 'penguins_size.csv') -> pd.DataFrame:
    """
    Carrega o DataFrame raw usando um caminho relativo robusto.
    """
    # Define o caminho do arquivo de dados.
    # Path(__file__).resolve(): Pega o caminho absoluto deste script.
    # .parent.parent.parent: Sobe de /penguin-analysis -> /src -> Raiz do Projeto
    data_path = Path(__file__).resolve().parent.parent.parent / 'data' / filename
    
    if not data_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {data_path}. Verifique a estrutura de pastas.")

    return pd.read_csv(data_path)

def clean_penguins_size(df: pd.DataFrame) -> pd.DataFrame:
    # ... (Seu código de limpeza vai aqui, como antes) ...
    # ... (Seu código de limpeza vai aqui, como antes) ...
    
    df_clean = df.copy()

    # Padronizar espécies
    df_clean["species"] = df_clean["species"].astype(str).str.strip()

    # Padronizar sexo e converter valores inválidos em NaN
    df_clean["sex"] = (
        df_clean["sex"]
        .astype(str)
        .str.strip()
        .str.upper()
        .replace(INVALID_SEX_VALUES, pd.NA)
    )

    # Um único dropna
    # Garante que 'species' e 'sex' também sejam verificados
    df_clean = df_clean.dropna(
        subset=["species", "sex", *num_cols_clean]
    )

    return df_clean

if __name__ == "__main__":
    """
    Este bloco só é executado se você rodar o arquivo diretamente:
    python src/penguin-analysis/clean_penguins_size.py
    Não é executado quando o arquivo é importado em um notebook.
    """
    print("--- Executando o Módulo de Limpeza de Dados ---")
    
    # 1. Carrega os dados raw
    raw_df = load_raw_data()
    print(f"Dados brutos carregados: {raw_df.shape[0]} linhas.")
    
    # 2. Aplica a limpeza
    cleaned_df = clean_penguins_size(raw_df)
    print(f"Dados limpos gerados: {cleaned_df.shape[0]} linhas. ({raw_df.shape[0] - cleaned_df.shape[0]} removidas)")
    
    # Você poderia salvar o DataFrame limpo aqui, se quisesse
    # cleaned_df.to_csv("caminho/para/data_limpa.csv", index=False)

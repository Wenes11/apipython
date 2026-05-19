import pandas as pd

# -----------------------------------------
# 1. EXTRAÇÃO (Extract)
# -----------------------------------------
def extract_data(file_path):
    """Lê os dados dos clientes a partir de um arquivo CSV."""
    print(f"Extraindo dados de {file_path}...")
    return pd.read_csv(file_path)

# -----------------------------------------
# 2. TRANSFORMAÇÃO (Transform)
# -----------------------------------------
def generate_ai_message(nome):
    """
    Simula uma chamada de IA para gerar uma mensagem personalizada.
    Na prática, aqui entraria a requisição para a API (OpenAI, Gemini, etc).
    """
    return f"{nome}, que tal explorar novos investimentos com as vantagens exclusivas do seu cartão?"

def transform_data(df):
    """Aplica a regra de negócio e enriquece os dados extraídos."""
    print("Transformando dados e gerando mensagens...")
    # Cria uma nova coluna aplicando a função de geração de mensagem para cada linha
    df['Mensagem_Marketing'] = df['Nome'].apply(generate_ai_message)
    return df

# -----------------------------------------
# 3. CARREGAMENTO (Load)
# -----------------------------------------
def load_data(df, output_path):
    """Salva os dados transformados no destino final."""
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"Dados carregados com sucesso em {output_path}!")

# -----------------------------------------
# Execução do Fluxo
# -----------------------------------------
if __name__ == "__main__":
    input_file = "clientes_base.csv"
    output_file = "clientes_enriquecidos.csv"

    # Preparação: Criando o CSV de origem (Mock de Dados para a Alternativa 2)
    pd.DataFrame({
        'ID': [1, 2, 3],
        'Nome': ['João Vitor', 'Ana', 'Marcos'],
        'Conta': ['1010-1', '2020-2', '3030-3'],
        'Cartao': ['**** 1234', '**** 5678', '**** 9012']
    }).to_csv(input_file, index=False)

    # Rodando o processo ETL
    df_bruto = extract_data(input_file)
    df_transformado = transform_data(df_bruto)
    load_data(df_transformado, output_file)

    # Exibindo o resultado final para validação
    print("\nPrévia dos dados enriquecidos:")
    print(df_transformado[['Nome', 'Mensagem_Marketing']].head())

1. **Extração (Extract):** Leitura de uma base de dados local estruturada (`clientes_base.csv`) contendo informações cadastrais básicas como ID, Nome, Número da Conta e Número do Cartão.
2. **Transformação (Transform):** Aplicação de regras de negócio para higienização de dados e enriquecimento textual através de engenharia de prompt/mensageria personalizada voltada para engajamento em investimentos.
3. **Carregamento (Load):** Consolidação dos dados originais e das novas colunas geradas em um arquivo final (`clientes_enriquecidos.csv`), pronto para ser consumido por equipes de CRM ou dashboards analíticos.

---

## 📋 Estrutura dos Dados

### Base de Entrada (`clientes_base.csv`)
| Coluna | Tipo | Descrição |
| :--- | :--- | :--- |
| `ID` | Integer | Identificador único do cliente. |
| `Nome` | String | Nome completo ou primeiro nome do cliente. |
| `Conta` | String | Número da conta bancária formatado. |
| `Cartao` | String | Máscara do cartão de crédito associado. |

### Base de Saída (`clientes_enriquecidos.csv`)
Inclui todas as colunas anteriores acrescida de:
* `Mensagem_Marketing` (String): Texto altamente personalizado gerado com foco em conversão e fidelização.

---

## 💻 Implementação do Código

O script abaixo utiliza a biblioteca `pandas` para a manipulação eficiente dos dataframes e está modularizado para seguir as melhores práticas de desenvolvimento de software (`Clean Code`).

```python
import pandas as pd
import os

# ==============================================================================
# 1. ETAPA DE EXTRAÇÃO (EXTRACT)
# ==============================================================================
def extrair_dados(caminho_arquivo: str) -> pd.DataFrame:
    \"\"\"
    Realiza a leitura do arquivo CSV de entrada.
    Inclui tratamento de exceção para garantir a resiliência do pipeline.
    \"\"\"
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Erro crítico: O arquivo {caminho_arquivo} não foi localizado.")
    
    print(f"[EXTRACT] Extraindo dados com sucesso de: {caminho_arquivo}")
    return pd.read_csv(caminho_arquivo)

# ==============================================================================
# 2. ETAPA DE TRANSFORMAÇÃO (TRANSFORM)
# ==============================================================================
def construir_mensagem_personalizada(nome: str) -> str:
    \"\"\"
    Simula a inteligência de negócios ou uma chamada de LLM (como Gemini/OpenAI).
    Gera um insight personalizado focado no perfil do cliente.
    \"\"\"
    return (f"Olá, {nome}! Notamos o seu perfil exclusivo. Que tal diversificar sua carteira "
            f"hoje? Acesse o app e descubra investimentos sob medida para o seu cartão.")

def transformar_dados(df: pd.DataFrame) -> pd.DataFrame:
    \"\"\"
    Aplica as transformações necessárias na base de dados.
    Mapeia e enriquece a estrutura com a nova coluna de marketing.
    \"\"\"
    print("[TRANSFORM] Iniciando a etapa de transformação e enriquecimento...")
    
    # Garantir que cópias explícitas sejam usadas para evitar SettingWithCopyWarning
    df_transformado = df.copy()
    
    # Aplicação da regra de negócio linha por linha de forma vetorizada com .apply()
    df_transformado['Mensagem_Marketing'] = df_transformado['Nome'].apply(construir_mensagem_personalizada)
    
    print("[TRANSFORM] Transformação concluída com sucesso.")
    return df_transformado

# ==============================================================================
# 3. ETAPA DE CARREGAMENTO (LOAD)
# ==============================================================================
def carregar_dados(df: pd.DataFrame, caminho_saida: str) -> None:
    \"\"\"
    Salva o DataFrame transformado de volta em um arquivo CSV de saída.
    \"\"\"
    print(f"[LOAD] Gravando os dados enriquecidos em: {caminho_saida}")
    df.to_csv(caminho_saida, index=False, encoding='utf-8')
    print("[LOAD] Processo de carga finalizado sem erros.")

# ==============================================================================
# ORQUESTRAÇÃO DO PIPELINE (MAIN)
# ==============================================================================
def executar_pipeline():
    arquivo_input = "clientes_base.csv"
    arquivo_output = "clientes_enriquecidos.csv"
    
    # Configuração de um Mock Data inicial caso o arquivo de entrada não exista
    if not os.path.exists(arquivo_input):
        print(f"[*] Arquivo '{arquivo_input}' não encontrado. Criando base de simulação...")
        dados_mock = {
            'ID': [1001, 1002, 1003, 1004],
            'Nome': ['Carlos Silva', 'Mariana Costa', 'Roberto Souza', 'Beatriz Reis'],
            'Conta': ['010234-5', '010567-8', '020112-3', '030445-6'],
            'Cartao': ['**** 4512', '**** 8956', '**** 1278', '**** 3489']
        }
        pd.DataFrame(dados_mock).to_csv(arquivo_input, index=False)
    
    # Execução sequencial do pipeline ETL
    try:
        dados_brutos = extrair_dados(arquivo_input)
        dados_processados = transformar_dados(dados_brutos)
        carregar_dados(dados_processados, arquivo_output)
        
        print("\\n🚀 PIPELINE EXECUTADO COM SUCESSO! Resultado final:")
        print(dados_processados[['Nome', 'Mensagem_Marketing']].to_string(index=False))
        
    except Exception as e:
        print(f"\\n[ERRO CRÍTICO] Falha na execução do pipeline: {str(e)}")

if __name__ == "__main__":
    executar_pipeline()

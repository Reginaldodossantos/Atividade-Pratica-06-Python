import csv

arquivo = input("Digite o arquivo /caminho do CSV (ex.csv): ").strip()
if not arquivo.lower().endswith(".csv"):
    arquivo += ".csv"

try:
    with open(arquivo, "r", newline="", encoding="utf-8") as f:
        leitor = csv.reader(f)
        for linha in leitor:
            print(linha)  # cada linha aparece como uma lista

except FileNotFoundError:
    print(f"❌ Arquivo não encontrado: {arquivo}")
except OSError as e:
    print(f"❌ Erro ao ler o arquivo '{arquivo}': {e}")


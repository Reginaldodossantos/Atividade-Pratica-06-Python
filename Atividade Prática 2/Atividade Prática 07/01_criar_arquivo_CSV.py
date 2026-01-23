import csv

def main():
    
    pessoas = [
        ["Ana", 24, "São Paulo", "Arquiteta"],
        ["Bruno", 31, "Curitiba", "Engenheiro"],
        ["Carla", 19, "Salvador", "Estudante"],
        ["Rafael", 32, "Recife", "Motorista"],
        ["Diogo", 54, "Mato Grosso", "Comerciante"],
        ["Elaine", 75, "Minas Gerais", "Dona de casa"],
        ["Alfredo", 19, "Rio de Janeiro", "Jovem Aprendiz"],
    ]

    # 2) Pede o nome/caminho do arquivo
    arquivo = input("Digite o nome/caminho do arquivo CSV para salvar (ex: pessoas.csv): ").strip()

    # usa um nome padrão
    if not arquivo:
        arquivo = "pessoas.csv"

    # Garante extensão .csv
    if not arquivo.lower().endswith(".csv"):
        arquivo += ".csv"

    cabecalhos = ["nome", "idade", "cidade", "profissão"]

    # 3) Escreve no CSV com tratamento de erros
    try:
        with open(arquivo, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(cabecalhos)   # cabeçalho
            writer.writerows(pessoas)     # dados 

        # 4) Confirma a gravação
        print(f"✅ Dados gravados com sucesso no arquivo: {arquivo}")

    except PermissionError:
        print("❌ Erro: sem permissão para escrever o arquivo (talvez ele esteja aberto ou a pasta é protegida).")
    except OSError as e:
        print(f"❌ Erro ao escrever o arquivo: {e}")

if __name__ == "__main__":
    main()

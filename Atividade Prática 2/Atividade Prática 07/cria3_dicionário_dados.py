import json

def main():
    try:
        pessoa = {
            "nome": input("Nome: ").strip(),
            "idade": int(input("Idade: ").strip()),
            "cidade": input("Cidade: ").strip()
        }
    except ValueError:
        print("❌ Erro: idade precisa ser um número inteiro.")
        return

    arquivo = input("Arquivo JSON (ex: pessoa.json): ").strip() or "pessoa.json"
    if not arquivo.lower().endswith(".json"):
        arquivo += ".json"

    try:
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(pessoa, f)
        print(f"✅ Dados salvos em: {arquivo}")
    except OSError as e:
        print(f"❌ Erro na escrita do arquivo: {e}")
        return

    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)
        print("📄 Dados lidos:", dados)
    except (FileNotFoundError, json.JSONDecodeError, OSError) as e:
        print(f"❌ Erro ao ler o arquivo: {e}")

if __name__ == "__main__":
    main()

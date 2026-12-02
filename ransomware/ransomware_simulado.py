
from pathlib import Path
from cryptography.fernet import Fernet

# Diretórios exclusivos do laboratório
BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "arquivos_teste"
KEY_FILE = BASE_DIR / "chave_teste.key"
NOTE_FILE = BASE_DIR / "MENSAGEM_DE_RESGATE.txt"


def preparar():
    ""Cria arquivos fictícios para os experimentos."""
    TEST_DIR.mkdir(exist_ok=True)

    arquivos = {
        "documento.txt": "Este e um documento ficticio do laboratorio.",
        "senhas_ficticias.txt": "usuario: teste\nsenha: exemplo123",
        "anotacoes.txt": "Arquivo utilizado para demonstracao."
    }

    for nome, conteudo in arquivos.items():
        destino = TEST_DIR / nome

        if not destino.exists():
            destino.write_text(conteudo, encoding="utf-8")

    print("[+] Arquivos de teste preparados.")


def criptografar():
    """Cria cópias criptografadas dos arquivos fictícios."""
    if not TEST_DIR.is_dir():
        print("[-] Execute preparar primeiro.")
        return

    if not KEY_FILE.exists():
        chave = Fernet.generate_key()
        KEY_FILE.write_bytes(chave)
    else:
        chave = KEY_FILE.read_bytes()

    fernet = Fernet(chave)

    arquivos = list(TEST_DIR.glob("*.txt"))

    if not arquivos:
        print("[-] Nenhum arquivo de teste encontrado.")
        return

    for arquivo in arquivos:
        destino = arquivo.with_name(arquivo.name + ".locked")

        if destino.exists():
            print(f"[!] Copia ja existe: {destino.name}")
            continue

        conteudo = arquivo.read_bytes()

  
        criptografado = fernet.encrypt(conteudo)
        destino.write_bytes(criptografado)

        print(f"[+] Copia criptografada: {destino.name}")

    NOTE_FILE.write_text(
        "SIMULACAO DE RANSOMWARE\n"
        "Este e um experimento educacional.\n"
        "Nenhum arquivo original foi removido.\n"
        "Utilize a chave local do laboratorio para restaurar "
        "as copias de teste.\n",
        encoding="utf-8"
    )

    print("[+] Mensagem demonstrativa criada.")


def descriptografar():
    """Restaura as cópias utilizando a chave local."""
    if not KEY_FILE.exists():
        print("[-] Chave nao encontrada.")
        return

    fernet = Fernet(KEY_FILE.read_bytes())
    arquivos = list(TEST_DIR.glob("*.locked"))

    if not arquivos:
        print("[-] Nenhuma copia criptografada encontrada.")
        return

    for arquivo in arquivos:
        try:
            conteudo = fernet.decrypt(arquivo.read_bytes())

            nome_original = arquivo.name.removesuffix(".locked")
            destino = TEST_DIR / (nome_original + ".restaurado")

            destino.write_bytes(conteudo)

            print(f"[+] Arquivo restaurado: {destino.name}")

        except Exception as erro:
            print(f"[-] Falha ao restaurar {arquivo.name}: {erro}")


if __name__ == "__main__":
    print("=== RANSOMWARE SIMULADO ===")
    print("1 - Preparar arquivos")
    print("2 - Criptografar copias")
    print("3 - Descriptografar copias")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        preparar()
    elif opcao == "2":
        criptografar()
    elif opcao == "3":
        descriptografar()
    else:
        print("Opcao invalida.")


from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "registros.txt"


def registrar_entrada():
    print("=== KEYLOGGER SIMULADO ===")
    print("Laboratorio educacional de registro de entradas.")
    print("Digite somente informacoes ficticias.")
    print("Digite SAIR para encerrar.\n")

    while True:
        entrada = input("Digite uma mensagem: ")

        if entrada.strip().upper() == "SAIR":
            print("[+] Experimento encerrado.")
            break

        horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        with LOG_FILE.open("a", encoding="utf-8") as arquivo:
            arquivo.write(f"[{horario}] {entrada}\n")

        print("[+] Entrada registrada localmente.")


def visualizar_registros():
    if not LOG_FILE.exists():
        print("[-] Nenhum registro encontrado.")
        return

    print("\n=== REGISTROS DO LABORATORIO ===")

    print(LOG_FILE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    registrar_entrada()

    opcao = input("\nDeseja visualizar os registros? (s/n): ")

    if opcao.lower() == "s":
        visualizar_registros()

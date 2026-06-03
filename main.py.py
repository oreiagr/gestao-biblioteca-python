import os
import shutil

DIRETORIO_BASE = "acervo_biblioteca"

def inicializar_sistema():
    """Cria o diretório base se não existir."""
    if not os.path.exists(DIRETORIO_BASE):
        os.makedirs(DIRETORIO_BASE)

def adicionar_documento():
    nome_arquivo = input("Nome do arquivo (ex: artigo.pdf): ")
    ano = input("Ano de publicação: ")
    tipo = nome_arquivo.split('.')[-1].lower() if '.' in nome_arquivo else 'desconhecido'
    
    caminho_destino = os.path.join(DIRETORIO_BASE, ano, tipo)
    if not os.path.exists(caminho_destino):
        os.makedirs(caminho_destino)
    
    caminho_completo = os.path.join(caminho_destino, nome_arquivo)
    
    # Simula a criação/adição do arquivo no sistema
    with open(caminho_completo, 'w') as f:
        f.write("Conteúdo do documento digital.")
    
    print(f"\n[Sucesso] Documento '{nome_arquivo}' adicionado em: {caminho_destino}")

def listar_documentos():
    print("\n--- Acervo da Biblioteca Digital ---")
    if not os.listdir(DIRETORIO_BASE):
        print("A biblioteca está vazia.")
        return

    for ano in sorted(os.listdir(DIRETORIO_BASE)):
        caminho_ano = os.path.join(DIRETORIO_BASE, ano)
        if os.path.isdir(caminho_ano):
            print(f"\nAno: {ano}")
            for tipo in sorted(os.listdir(caminho_ano)):
                caminho_tipo = os.path.join(caminho_ano, tipo)
                if os.path.isdir(caminho_tipo):
                    print(f"  Tipo: {tipo.upper()}")
                    for arquivo in os.listdir(caminho_tipo):
                        print(f"    - {arquivo}")

def renomear_documento():
    listar_documentos()
    ano = input("\nAno do arquivo que deseja renomear: ")
    tipo = input("Tipo do arquivo (ex: pdf, epub): ")
    nome_atual = input("Nome atual do arquivo: ")
    novo_nome = input("Novo nome do arquivo (com extensão): ")
    
    caminho_antigo = os.path.join(DIRETORIO_BASE, ano, tipo, nome_atual)
    caminho_novo = os.path.join(DIRETORIO_BASE, ano, tipo, novo_nome)
    
    if os.path.exists(caminho_antigo):
        os.rename(caminho_antigo, caminho_novo)
        print(f"\n[Sucesso] Arquivo renomeado para '{novo_nome}'.")
    else:
        print("\n[Erro] Arquivo não encontrado. Verifique o ano, tipo e nome.")

def remover_documento():
    listar_documentos()
    ano = input("\nAno do arquivo que deseja remover: ")
    tipo = input("Tipo do arquivo (ex: pdf, epub): ")
    nome_arquivo = input("Nome do arquivo a ser removido: ")
    
    caminho_arquivo = os.path.join(DIRETORIO_BASE, ano, tipo, nome_arquivo)
    
    if os.path.exists(caminho_arquivo):
        confirmacao = input(f"Tem certeza que deseja excluir '{nome_arquivo}'? (s/n): ")
        if confirmacao.lower() == 's':
            os.remove(caminho_arquivo)
            print("\n[Sucesso] Documento removido.")
    else:
        print("\n[Erro] Arquivo não encontrado.")

def menu():
    inicializar_sistema()
    while True:
        print("\n" + "="*40)
        print(" SISTEMA DE GESTÃO DA BIBLIOTECA DIGITAL ")
        print("="*40)
        print("1. Adicionar documento")
        print("2. Listar documentos")
        print("3. Renomear documento")
        print("4. Remover documento")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_documento()
        elif opcao == '2':
            listar_documentos()
        elif opcao == '3':
            renomear_documento()
        elif opcao == '4':
            remover_documento()
        elif opcao == '5':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
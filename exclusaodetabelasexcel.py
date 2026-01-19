import os

arquivos = ["cadastros_info.xlsx", "logins_info.xlsx", "salas_info.xlsx", "reservas_info.xlsx"]

diretorio = os.getcwd()

for arquivo in arquivos:
    caminho_arquivo = os.path.join(diretorio, arquivo) 
    if os.path.exists(caminho_arquivo):
        os.remove(caminho_arquivo) 
        print(f"Arquivo '{arquivo}' excluído com sucesso!")
    else:
        print(f"O arquivo '{arquivo}' não existe!")
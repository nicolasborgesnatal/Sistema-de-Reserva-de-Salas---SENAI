import os
import pandas as pd

diretorio_atual = os.getcwd()

df_vazio = pd.DataFrame()
df_vazio.to_excel(os.path.join(diretorio_atual, "cadastros_info.xlsx"), index=False)
df_vazio.to_excel(os.path.join(diretorio_atual, "logins_info.xlsx"), index=False)
df_vazio.to_excel(os.path.join(diretorio_atual, "salas_info.xlsx"), index=False)
df_vazio.to_excel(os.path.join(diretorio_atual, "reservas_info.xlsx"), index=False)

print("Arquivos criados com sucesso.")
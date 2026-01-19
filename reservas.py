import tkinter
import customtkinter as ctk
from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox,ttk
import mysql.connector
import pandas as pd
import openpyxl
import tkinter as tk
from tkcalendar import DateEntry
from datetime import date, timedelta


window = ctk.CTk()

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Senai125@",
    "database": "reservadesalassenaidiadema",
}

class Application:
    def __init__(self):
        self.window = window
        self.theme()
        self.screen()
        self.login_screen()
        window.mainloop()

    @staticmethod
    def theme():
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

    def screen(self):
        window.geometry("800x500")
        window.title("Reservas de Salas - SENAI Manuel Garcia Filho")
        window.iconbitmap("favicon.ico")
        window.resizable(False, False)

    def login_screen(self):
        original_image_1 = Image.open("images/login (2).png")
        original_image_2 = Image.open("images/pessoas.png")

        new_width_1 = 350
        new_height_1 = 150
        resized_image_1 = original_image_1.resize((new_width_1, new_height_1))
        img_1 = ImageTk.PhotoImage(resized_image_1)

        new_width_2 = 350
        new_height_2 = 350
        resized_image_2 = original_image_2.resize((new_width_2, new_height_2))
        img_2 = ImageTk.PhotoImage(resized_image_2)

        label_img_1 = ctk.CTkButton(master=window, image=img_1, text=None, hover=None, fg_color='transparent')
        label_img_1.image = img_1
        label_img_1.place(x=90, y=55)
        label_img_1.configure(text='')

        label_img_2 = ctk.CTkButton(master=window, image=img_2, text=None, hover=None, fg_color='transparent')
        label_img_2.image = img_2
        label_img_2.place(x=90, y=190)
        label_img_2.configure(text='')

        login_frame = ctk.CTkFrame(master=window, width=350, height=396)
        login_frame.pack(side=RIGHT)

        label = ctk.CTkLabel(master=login_frame, text="Faça seu Login!", font=("JetBrains mono", 20)).place(x=105, y=40)

        username_entry = ctk.CTkEntry(master=login_frame, placeholder_text="Nome de usuário", width=300, font=("JetBrains mono", 14))
        username_entry.place(x=25, y=105)
        username_label = ctk.CTkLabel(master=login_frame, text="* Preencha o campo acima para continuar.", text_color="#b81414", font=("JetBrains mono", 10)).place(x=25, y=135)

        password_entry = ctk.CTkEntry(master=login_frame, placeholder_text="Senha", width=300, font=("JetBrains mono", 14), show="°")
        password_entry.place(x=25, y=175)
        password_label = ctk.CTkLabel(master=login_frame, text="* Preencha o campo acima para continuar.", text_color="#b81414", font=("JetBrains mono", 10)).place(x=25, y=205)

        checkbox = ctk.CTkCheckBox(master=login_frame, text="Lembre-se de mim!", font=("JetBrains mono", 10)).place(x=25, y=240)

        def login():
            Nome = username_entry.get()
            Senha = password_entry.get()
            connection = mysql.connector.connect(**db_config)
            cursor = connection.cursor()
            
            query = "SELECT * FROM Cadastros WHERE NomedeUsuario = %s and Senha = %s"
            cursor.execute(query, (Nome, Senha))
            result = cursor.fetchone()
            
            if result:
                query = "INSERT INTO Logins (NomedeUsuario, Senha) VALUES (%s, %s)"
                cursor.execute(query, (Nome, Senha))
                connection.commit()
                messagebox.showinfo(title="Atenção!", message="Login realizado com sucesso!")
                login_df = pd.DataFrame({"Nome de Usuário": [Nome], "Senha": [Senha]})
                existing_login_data = pd.read_excel("logins_info.xlsx")
                updated_login_data = pd.concat([existing_login_data, login_df], ignore_index=True)
                updated_login_data.to_excel("logins_info.xlsx", index=False)
                
                login_frame.pack_forget()
                self.Reservas_Screen()
                
            else:
                messagebox.showerror(title="Atenção!", message="Usuário e senha incorretos ou não cadastrados!")
                username_entry.delete(0, END)
                password_entry.delete(0, END)
                
                cursor.close()
                
                connection.close()

        login_button = ctk.CTkButton(master=login_frame, text="Login", width=300, hover_color='#275fcf', font=("JetBrains mono", 10), command=login)
        login_button.place(x=25, y=285)
        register_span = ctk.CTkLabel(master=login_frame, text="Ainda não possui uma conta?", font=("JetBrains mono", 10)).place(x=25, y=325)

        def Register_Screen():
            login_frame.pack_forget()

            register_frame = ctk.CTkFrame(master=window, width=350, height=396)
            register_frame.pack(side=RIGHT)

            label = ctk.CTkLabel(master=register_frame, text="Cadastre-se!", font=("JetBrains mono", 20)).place(x=105, y=20)

            span = ctk.CTkLabel(master=register_frame, text="* Os campos abaixo são obrigatórios.", font=("Jetbrains mono", 10), text_color="#b81414").place(x=25, y=65)

            username_entry = ctk.CTkEntry(master=register_frame, placeholder_text="Crie seu nome de usuário", width=300, font=("JetBrains mono", 14))
            username_entry.place(x=25, y=105)

            email_entry = ctk.CTkEntry(master=register_frame, placeholder_text="Digite seu e-mail", width=300, font=("JetBrains mono", 14))
            email_entry.place(x=25, y=145)

            nif_entry = ctk.CTkEntry(master=register_frame, placeholder_text="Digite seu NIF", width=300, font=("JetBrains mono", 14))
            nif_entry.place(x=25, y=185)

            password_entry = ctk.CTkEntry(master=register_frame, placeholder_text="Crie uma senha", width=300, font=("JetBrains mono", 14), show="°")
            password_entry.place(x=25, y=225)

            checkbox = ctk.CTkCheckBox(master=register_frame, text="Li e concordo com os termos de condição.", font=("JetBrains mono", 10)).place(x=25, y=270)

            def back():
                register_frame.pack_forget()
                self.login_screen()


            back_to_login_button = ctk.CTkButton(master=register_frame, text="Voltar para o login", hover_color='#275fcf', width=145, command=back).place(x=25, y=315)


            def save_user():
                Nome = username_entry.get()
                Email = email_entry.get()
                Nif = nif_entry.get()
                Senha = password_entry.get()

                connection = mysql.connector.connect(**db_config)
                cursor = connection.cursor()

                query_check_username = "SELECT * FROM Cadastros WHERE NomedeUsuario = %s"
                cursor.execute(query_check_username, (Nome,))
                existing_user = cursor.fetchone()

                if existing_user:
                    messagebox.showerror(title="Atenção!", message="Nome de usuário já cadastrado. Por favor, escolha outro e digite novamente!")
                    username_entry.delete(0, END)
                    email_entry.delete(0, END)
                    nif_entry.delete(0, END)
                    password_entry.delete(0, END)
                else:
                    query_insert = "INSERT INTO Cadastros (NomedeUsuario, Email, NIF, Senha) VALUES (%s, %s, %s, %s)"
                    cursor.execute(query_insert, (Nome, Email, Nif, Senha))
                    connection.commit()
                    messagebox.showinfo(title="Atenção!", message="Usuário cadastrado com sucesso!")
                    register_frame.pack_forget()
                    self.login_screen()
                    user_df = pd.DataFrame({"Nome de Usuário": [Nome], "Email": [Email], "NIF": [Nif], "Senha": [Senha]})
                    existing_user_data = pd.read_excel("cadastros_info.xlsx")
                    updated_user_data = pd.concat([existing_user_data, user_df], ignore_index=True)
                    updated_user_data.to_excel("cadastros_info.xlsx", index=False)

            

                cursor.close()
                connection.close()


            save_rg = ctk.CTkButton(master=register_frame, text="Cadastrar", fg_color='green', hover_color='#40A130', width=145, command=save_user).place(x=185, y=315)

        register_button = ctk.CTkButton(master=login_frame, text="Cadastre-se!", fg_color='green', hover_color='#40A130', width=150, command=Register_Screen, font=("JetBrains mono", 10)).place(x=175, y=325)

    def Reservas_Screen(self):
        reserva_frame = ctk.CTkFrame(master=window, width=350, height=396)
        reserva_frame.pack(side=RIGHT)
        label = ctk.CTkLabel(master=reserva_frame, text="Faça a sua reserva!", font=("JetBrains mono", 20)).place(x=90, y=5)
        span = ctk.CTkLabel(master=reserva_frame, text="* Os campos abaixo são obrigatórios.", font=("Jetbrains mono", 10), text_color="#b81414").place(x=25, y=40)
        nomedereserva = ctk.CTkEntry(master=reserva_frame, placeholder_text="Digite o nome do docente", width=300, font=("JetBrains mono", 14))
        nomedereserva.place(x=25, y=70)
        nifdereserva = ctk.CTkEntry(master=reserva_frame, placeholder_text="Digite o NIF do docente", width=300, font=("JetBrains mono", 14))
        nifdereserva.place(x=25, y=110)
        choices = []
        label_sala = ctk.CTkLabel(master=reserva_frame, text="Selecione o nome da sala:", font=("JetBrains mono", 14), text_color="gray")
        label_sala.place(x=25, y=147)
        nome_sala = ttk.Combobox(master=reserva_frame, values=choices, width=70, height=15)
        nome_sala.pack(anchor=tkinter.W)
        nome_sala.place(x=40, y=262)
        label_data_inicio = ctk.CTkLabel(master=reserva_frame, text="Data de início:", font=("JetBrains mono", 14), text_color="gray")
        label_data_inicio.place(x=25, y=200)
        data_inicio_entry = DateEntry(master=reserva_frame, width=15, height=15, font=("JetBrains mono", 14), date_pattern='dd/mm/yyyy')
        data_inicio_entry.place(x=40, y=342)
        label_data_fim = ctk.CTkLabel(master=reserva_frame, text="Data de término:", font=("JetBrains mono", 14), text_color="gray")
        label_data_fim.place(x=192, y=200)
        data_fim_entry = DateEntry(master=reserva_frame, width=15, height=15, font=("JetBrains mono", 14), date_pattern='dd/mm/yyyy')
        data_fim_entry.place(x=290, y=342)
        choices_periodo = ['Manhã', 'Tarde', 'Noite']
        label_periodo_dia = ctk.CTkLabel(master=reserva_frame, text="Período desejado:", font=("JetBrains mono", 14), text_color="gray")
        label_periodo_dia.place(x=116, y=254)
        periodo_dia_entry = ttk.Combobox(master=reserva_frame, values=choices_periodo, width=28, height=70)
        periodo_dia_entry.place(x=160, y=424)

        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        query_salas = "SELECT NomedaSalaNova FROM Salas"
        cursor.execute(query_salas)
        salas = cursor.fetchall()
        nomes_salas = [sala[0] for sala in salas]
        nome_sala['values'] = nomes_salas
        cursor.close()
        connection.close()


        def save_reserva():
            nome_reserva = nomedereserva.get()
            nif_reserva = nifdereserva.get()
            selected_sala = nome_sala.get()
            data_inicio = data_inicio_entry.get_date()
            data_fim = data_fim_entry.get_date()
            periodo_dia = periodo_dia_entry.get()
    
            connection = mysql.connector.connect(**db_config)
            cursor = connection.cursor()
            
            query_check = "SELECT * FROM Reservas WHERE NomedaSala = %s AND DatadeIniciodaReserva <= %s AND DatadeFimdaReserva >= %s AND PeriododoDiadaReserva = %s"
            cursor.execute(query_check, (selected_sala, data_fim, data_inicio, periodo_dia))
            existing_reservations = cursor.fetchall()
    
            if existing_reservations:
                messagebox.showerror(title="Atenção!", message="Sala já reservada para a mesma data e período. Por favor, escolha outra sala, data ou período!")
                nome_sala.set("")
                data_inicio_entry.delete(0, END)
                data_fim_entry.delete(0, END)
                periodo_dia_entry.set("")
            else:
                query_insert = "INSERT INTO Reservas (Nome, NIF, NomedaSala, DatadeIniciodaReserva, DatadeFimdaReserva, PeriododoDiadaReserva) VALUES (%s, %s, %s, %s, %s, %s)"
                cursor.execute(query_insert, (nome_reserva, nif_reserva, selected_sala, data_inicio, data_fim, periodo_dia))
                connection.commit()
        
                reserva_df = pd.DataFrame({"Nome do Docente": [nome_reserva], "NIF do Docente": [nif_reserva], "Nome da Sala": [selected_sala], "Data de Início da Reserva": [data_inicio], "Data do Fim da Reserva": [data_fim], "Período do Dia da Reserva": [periodo_dia]})
                existing_reserva_data = pd.read_excel("reservas_info.xlsx")
                updated_reserva_data = pd.concat([existing_reserva_data, reserva_df], ignore_index=True)
                updated_reserva_data.to_excel("reservas_info.xlsx", index=False)
        
                messagebox.showinfo(title="Atenção!", message="Reserva realizada com sucesso!")

                nomedereserva.delete(0, END)
                nifdereserva.delete(0, END)
                nome_sala.delete(0, END)
                data_inicio_entry.delete(0, END)
                data_fim_entry.delete(0, END)
                periodo_dia_entry.delete(0, END)

                cursor.close()
                connection.close()

        save_reserva_button = ctk.CTkButton(master=reserva_frame, text="Enviar", width=300, fg_color='green', hover_color='#40A130', font=("JetBrains mono", 10), command=save_reserva)
        save_reserva_button.place(x=25, y=320)

        def back_to_login():
            reserva_frame.pack_forget()
            self.login_screen()
            
        back_to_login_button = ctk.CTkButton(master=reserva_frame, text="Voltar para o login", hover_color='#275fcf', width=145, command=back_to_login).place(x=25, y=355)
       #scrapt
        def gerenciador_salas(): 
            def salvar_sala():
                nome_sala_nova = nomesalagerenciador.get()
                bloco_sala_novo = blocosala.get()
                choices.append(nome_sala_nova)
                nome_sala['values'] = choices
                connection = mysql.connector.connect(**db_config)
                cursor = connection.cursor()
                query_check_sala = "SELECT * FROM Salas WHERE NomedaSalaNova = %s"
                cursor.execute(query_check_sala, (nome_sala_nova,))
                existing_sala = cursor.fetchone()
                if existing_sala:
                    messagebox.showerror(title="Atenção!", message="Sala já cadastrada. Por favor, escolha outro nome.")
                else:
                    query_insert_sala = "INSERT INTO Salas (NomedaSalaNova, BlocodaSalaNova) VALUES (%s, %s)"
                    cursor.execute(query_insert_sala, (nome_sala_nova, bloco_sala_novo))
                    connection.commit()
                    messagebox.showinfo(title="Atenção!", message="Sala cadastrada com sucesso!")
                    cursor.close()
                    connection.close()
                    gerenciador_frame.pack_forget()
                    reserva_frame.pack(side=RIGHT)
                    connection = mysql.connector.connect(**db_config)
                    cursor = connection.cursor()
                    query_salas = "SELECT NomedaSalaNova FROM Salas"
                    cursor.execute(query_salas)
                    salas = cursor.fetchall()
                    nomes_salas = [sala[0] for sala in salas]
                    nome_sala['values'] = nomes_salas
                    cursor.close()
                    connection.close()
                    salas_df = pd.DataFrame({"Nome da": [nome_sala_nova], "Bloco da Sala": [bloco_sala_novo]})
                    existing_salas = pd.read_excel("salas_info.xlsx")
                    updated_salas = pd.concat([existing_salas, salas_df], ignore_index=True)
                    updated_salas.to_excel("salas_info.xlsx", index=False)

            def delete_sala():
                connection = mysql.connector.connect(**db_config)
                cursor = connection.cursor()
                query_salas = "SELECT NomedaSalaNova FROM Salas"
                cursor.execute(query_salas)
                salas = cursor.fetchall()
                nomes_salas = [sala[0] for sala in salas]
                nome_sala['values'] = nomes_salas
                cursor.close()
                connection.close()
                selected_sala = nomesalagerenciador.get()
                if selected_sala in choices:
                    choices.remove(selected_sala)
                    nome_sala['values'] = choices
                    nomesalagerenciador.delete(0, END)
                    blocosala.delete(0, END)
                    connection = mysql.connector.connect(**db_config)
                    cursor = connection.cursor()
                    query_delete_sala = "DELETE FROM Salas WHERE NomedaSalaNova = %s"
                    cursor.execute(query_delete_sala, (selected_sala,))
                    connection.commit()
                    salas_excel = pd.read_excel("salas_info.xlsx")
                    salas_excel = salas_excel[salas_excel["Nome da"] != selected_sala]
                    salas_excel.to_excel("salas_info.xlsx", index=False)
                    cursor.close()
                    connection.close()
                    gerenciador_frame.pack_forget()
                    reserva_frame.pack(side=RIGHT)
                if selected_sala in nomes_salas:
                    nomes_salas.remove(selected_sala)
                    nome_sala['values'] = nomes_salas
                    nomesalagerenciador.delete(0, END)
                    blocosala.delete(0, END)
                    messagebox.showinfo(title="Atenção!", message="Sala deletada com sucesso!")
                    connection = mysql.connector.connect(**db_config)
                    cursor = connection.cursor()
                    query_delete_sala = "DELETE FROM Salas WHERE NomedaSalaNova = %s"
                    cursor.execute(query_delete_sala, (selected_sala,))
                    connection.commit()
                    salas_excel = pd.read_excel("salas_info.xlsx")
                    salas_excel = salas_excel[salas_excel["Nome da"] != selected_sala]
                    salas_excel.to_excel("salas_info.xlsx", index=False)
                    cursor.close()
                    connection.close()
                    gerenciador_frame.pack_forget()
                    reserva_frame.pack(side=RIGHT)
                else:
                    messagebox.showerror(title="Atenção!", message="A sala não existe ou o nome está incorreto!")

            reserva_frame.pack_forget()
            gerenciador_frame = ctk.CTkFrame(master=window, width=350, height=396)
            gerenciador_frame.pack(side=RIGHT)
            label = ctk.CTkLabel(master=gerenciador_frame, text="Gerenciador de Salas", font=("JetBrains mono", 20)).place(x=80, y=35)
            nomesalagerenciador = ctk.CTkEntry(master=gerenciador_frame, placeholder_text="Digite o nome da sala", width=300, font=("JetBrains mono", 14))
            nomesalagerenciador.place(x=25, y=110)
            span = ctk.CTkLabel(master=gerenciador_frame, text="* Preencha o campo acima para continuar.", font=("Jetbrains mono", 10), text_color="#b81414").place(x=25, y=140)
            blocosala = ctk.CTkEntry(master=gerenciador_frame, placeholder_text="Digite o nome do bloco da sala", width=300, font=("JetBrains mono", 14))
            blocosala.place(x=25, y=180)
            span = ctk.CTkLabel(master=gerenciador_frame, text="* Preencha o campo acima para continuar.", font=("Jetbrains mono", 10), text_color="#b81414").place(x=25, y=210)
            salvar_button = ctk.CTkButton(master=gerenciador_frame, text="Salvar", width=300, fg_color='green', hover_color='#40A130', font=("JetBrains mono", 10), command=salvar_sala)
            salvar_button.place(x=25, y=270)

            def back_to_reservas():
                gerenciador_frame.pack_forget()
                self.Reservas_Screen() 
                connection = mysql.connector.connect(**db_config)
                cursor = connection.cursor()
                query_salas = "SELECT NomedaSalaNova FROM Salas"
                cursor.execute(query_salas)
                salas = cursor.fetchall()
                nomes_salas = [sala[0] for sala in salas]
                nome_sala['values'] = nomes_salas
                cursor.close()
                connection.close()
            
            back_to_reservas_button = ctk.CTkButton(master=gerenciador_frame, text="Voltar para a reserva", hover_color='#275fcf', width=145, command=back_to_reservas)
            back_to_reservas_button.place(x=25, y=310)
            delete_sala_button = ctk.CTkButton(master=gerenciador_frame, text="Deletar sala", hover_color='#275fcf', width=145, command=delete_sala)
            delete_sala_button.place(x=182, y=310)


        gerenciador_salas_button = ctk.CTkButton(master=reserva_frame, text="Gerenciador de salas", hover_color='#275fcf', width=145, command=gerenciador_salas)
        gerenciador_salas_button.place(x=182, y=355)    

Application()

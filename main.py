import customtkinter
from function import *

def orgCount():
    arq = list_files()
    count.configure(text=f'Foram organizados {arq} arquivos', text_color="green")

# UI/Main Window
app = customtkinter.CTk()
app.geometry("300x150")
app.title("Organizador de Arquivos")
customtkinter.set_appearance_mode("system")
app.grid_columnconfigure(0, weight=1)
app.grid_rowconfigure(0, weight=1)


# Text
label = customtkinter.CTkLabel(app, text="Organizador de Arquivos", font=('', 20))
label.pack(padx=20, pady=20)

# Button
button = customtkinter.CTkButton(app, text="Enter", command=orgCount)
button.pack()

# Contagem de arquivos
count = customtkinter.CTkLabel(app, text='')
count.pack(pady=10)

# Loop
app.mainloop()
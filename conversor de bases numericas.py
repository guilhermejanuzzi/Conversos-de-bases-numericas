import customtkinter as ctk
import pyperclip
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ConversorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Conversor Profissional")
        self.geometry("700x400")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.tipo = ctk.StringVar(value="Binário → Decimal")
        self.resultado = ctk.StringVar()
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        
        ctk.CTkLabel(self.sidebar, text="Conversões", font=("Arial", 16)).pack(pady=10)
        opcoes = [
            "Binário → Decimal",
            "Decimal → Binário",
            "Decimal → Hexadecimal",
            "Hexadecimal → Decimal",
            "Hexadecimal → Binario",
            "Binario → Hexadecimal"
        ]
        
        for op in opcoes:
            ctk.CTkRadioButton(
                self.sidebar,
                text=op,
                variable=self.tipo,
                value=op,
                command=self.converter
            ).pack(anchor="w", padx=20, pady=5)
            
        self.main = ctk.CTkFrame(self)
        self.main.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main.grid_columnconfigure(0, weight=1)
        self.entrada = ctk.CTkEntry(self.main, placeholder_text="Digite o número")
        self.entrada.grid(row=0, column=0, pady=10, sticky="ew")
        self.entrada.bind("<KeyRelease>", lambda e: self.converter())

        self.label_resultado = ctk.CTkLabel(
            self.main,
            textvariable=self.resultado,
            font=("Arial", 20)
        )
        self.label_resultado.grid(row=1, column=0, pady=20)

        self.btn_frame = ctk.CTkFrame(self.main)
        self.btn_frame.grid(row=2, column=0, pady=10)

        ctk.CTkButton(self.btn_frame, text="Copiar", command=self.copiar).pack(side="left", padx=5)
        ctk.CTkButton(self.btn_frame, text="Limpar", command=self.limpar).pack(side="left", padx=5)

        self.historico = ctk.CTkTextbox(self.main, height=120)
        self.historico.grid(row=3, column=0, pady=10, sticky="ew")
        self.historico.insert("end", "Histórico:\n")
        self.historico.configure(state="disabled")

    def converter(self):
        valor = self.entrada.get()
        tipo = self.tipo.get()

        try:
            if not valor:
                self.resultado.set("")
                return
            if tipo == "Binário → Decimal":
                res = str(int(valor, 2))
            elif tipo == "Decimal → Binário":
                res = bin(int(valor))[2:]
            elif tipo == "Decimal → Hexadecimal":
                res = hex(int(valor))[2:].upper()
            elif tipo == "Hexadecimal → Decimal":
                res = str(int(valor, 16))
            elif tipo == "Hexadecimal → Binario": 
                res = bin(int(valor, 16))[2:]            
            elif tipo == "Binario → Hexadecimal":
                res = hex(int(valor, 2))[2:].upper()

            self.resultado.set(res)
            self.salvar_historico(valor, tipo, res)

        except:
            self.resultado.set("Valor inválido")

    def copiar(self):
        if self.resultado.get():
            pyperclip.copy(self.resultado.get())

    def limpar(self):
        self.entrada.delete(0, "end")
        self.resultado.set("")

    def salvar_historico(self, entrada, tipo, resultado):
        agora = datetime.now().strftime("%H:%M:%S")

        self.historico.configure(state="normal")
        self.historico.insert("end", f"[{agora}] {tipo}: {entrada} → {resultado}\n")
        self.historico.configure(state="disabled")
        self.historico.see("end")
if __name__ == "__main__":
    app = ConversorApp()
    app.mainloop()

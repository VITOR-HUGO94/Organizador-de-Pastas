from pathlib import Path
from tkinter import *
from tkinter import ttk, filedialog, scrolledtext
from organizador_core import organizar, DEFAULT_MAPA_EXTENSOES

from pathlib import Path
from tkinter import *
from tkinter import ttk, filedialog, scrolledtext
from organizador_core import organizar, DEFAULT_MAPA_EXTENSOES

class OrganizadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Organizador de Arquivos")
        self.root.geometry("900x700")
        
        # Start with default mapping and all categories enabled
        self.mapa_extensoes = DEFAULT_MAPA_EXTENSOES.copy()
        self.categorias_habilitadas = {cat: True for cat in self.mapa_extensoes}
        
        self.simular_var = BooleanVar(value=True)
        
        self.criar_widgets()
        self.criar_widgets_categorias()
    
    def criar_widgets(self):
        # Frame principal (top part)
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=X, expand=False)  # Don't expand vertically
        
        # Linha 0: seleção da pasta
        ttk.Label(main_frame, text="Pasta de origem:").grid(row=0, column=0, sticky=W, pady=5)
        self.caminho_entry = ttk.Entry(main_frame, width=50)
        self.caminho_entry.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="Procurar", command=self.selecionar_pasta).grid(row=0, column=2, padx=5, pady=5)
        
        # Linha 1: modo simulação
        ttk.Checkbutton(main_frame, text="Simular apenas (não mover arquivos)", 
                        variable=self.simular_var).grid(row=1, column=0, columnspan=3, sticky=W, pady=5)
        
        # Linha 2: botão executar
        self.executar_btn = ttk.Button(main_frame, text="Organizar", command=self.executar_organizacao)
        self.executar_btn.grid(row=2, column=0, columnspan=3, pady=10)
            
        main_frame.columnconfigure(1, weight=1)
    
    def criar_widgets_categorias(self):
        cat_frame = ttk.LabelFrame(self.root, text="Gerenciar Categorias e Extensões", padding="5")
        cat_frame.pack(fill=BOTH, expand=True, pady=5, padx=10)

        # Left: Listbox with categories (show status)
        ttk.Label(cat_frame, text="Categorias (✔️ habilitada, ❌ desabilitada):").grid(row=0, column=0, sticky=W)
        self.categoria_listbox = Listbox(cat_frame, height=8, width=25)
        self.categoria_listbox.grid(row=1, column=0, padx=5, pady=2, sticky=NSEW)
        self.categoria_listbox.bind('<<ListboxSelect>>', self.on_categoria_selected)

        # Right: Extension entry and buttons
        ttk.Label(cat_frame, text="Extensões (separadas por vírgula):").grid(row=0, column=1, sticky=W)
        self.extensoes_entry = ttk.Entry(cat_frame, width=40)
        self.extensoes_entry.grid(row=1, column=1, padx=5, pady=2)

        btn_frame = ttk.Frame(cat_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=5)

        ttk.Button(btn_frame, text="Adicionar Categoria", command=self.adicionar_categoria).pack(side=LEFT, padx=2)
        ttk.Button(btn_frame, text="Atualizar Extensões", command=self.atualizar_extensoes).pack(side=LEFT, padx=2)
        ttk.Button(btn_frame, text="Remover Categoria", command=self.remover_categoria).pack(side=LEFT, padx=2)
        ttk.Button(btn_frame, text="Habilitar/Desabilitar", command=self.toggle_categoria).pack(side=LEFT, padx=2)

        cat_frame.columnconfigure(0, weight=1)
        cat_frame.columnconfigure(1, weight=2)
        cat_frame.rowconfigure(1, weight=1)

        # Log area
        log_frame = ttk.LabelFrame(self.root, text="Log", padding="5")
        log_frame.pack(fill=BOTH, expand=True, padx=10, pady=5)
        self.log_text = scrolledtext.ScrolledText(log_frame, width=80, height=12, wrap=WORD)
        self.log_text.pack(fill=BOTH, expand=True)

        self.atualizar_lista_categorias()

    def atualizar_lista_categorias(self):
        """Update listbox showing enabled/disabled status"""
        self.categoria_listbox.delete(0, END)
        for cat in self.mapa_extensoes.keys():
            status = "✔️" if self.categorias_habilitadas.get(cat, True) else "❌"
            self.categoria_listbox.insert(END, f"{status} {cat}")

    def on_categoria_selected(self, event):
        selection = self.categoria_listbox.curselection()
        if selection:
            # Extract category name (remove status prefix)
            item = self.categoria_listbox.get(selection[0])
            cat = item.split(" ", 1)[1]  # remove "✔️ " or "❌ "
            extensoes = ", ".join(self.mapa_extensoes[cat])
            self.extensoes_entry.delete(0, END)
            self.extensoes_entry.insert(0, extensoes)

    def adicionar_categoria(self):
        from tkinter.simpledialog import askstring
        cat = askstring("Nova Categoria", "Nome da categoria:")
        if cat and cat not in self.mapa_extensoes:
            self.mapa_extensoes[cat] = []
            self.categorias_habilitadas[cat] = True   # enabled by default
            self.atualizar_lista_categorias()
            self.atualizar_log(f"Categoria '{cat}' adicionada (habilitada).")

    def atualizar_extensoes(self):
        selection = self.categoria_listbox.curselection()
        if not selection:
            self.atualizar_log("Selecione uma categoria primeiro.")
            return
        item = self.categoria_listbox.get(selection[0])
        cat = item.split(" ", 1)[1]
        texto = self.extensoes_entry.get().strip()
        if texto:
            novas_extensoes = [ext.strip() if ext.strip().startswith('.') else f".{ext.strip()}"
                               for ext in texto.split(',') if ext.strip()]
            self.mapa_extensoes[cat] = novas_extensoes
            self.atualizar_log(f"Extensões para '{cat}' atualizadas: {novas_extensoes}")
        else:
            self.mapa_extensoes[cat] = []
            self.atualizar_log(f"Extensões para '{cat}' removidas.")

    def remover_categoria(self):
        selection = self.categoria_listbox.curselection()
        if selection:
            item = self.categoria_listbox.get(selection[0])
            cat = item.split(" ", 1)[1]
            del self.mapa_extensoes[cat]
            del self.categorias_habilitadas[cat]
            self.atualizar_lista_categorias()
            self.extensoes_entry.delete(0, END)
            self.atualizar_log(f"Categoria '{cat}' removida.")

    def toggle_categoria(self):
        """Enable/disable the selected category"""
        selection = self.categoria_listbox.curselection()
        if not selection:
            self.atualizar_log("Selecione uma categoria para habilitar/desabilitar.")
            return
        item = self.categoria_listbox.get(selection[0])
        cat = item.split(" ", 1)[1]
        current = self.categorias_habilitadas.get(cat, True)
        self.categorias_habilitadas[cat] = not current
        self.atualizar_lista_categorias()
        status = "habilitada" if not current else "desabilitada"
        self.atualizar_log(f"Categoria '{cat}' {status}.")

    def executar_organizacao(self):
            caminho = self.caminho_entry.get().strip()
            if not caminho:
                self.atualizar_log("ERRO: Selecione uma pasta de origem.")
                return
            caminho_path = Path(caminho)
            if not caminho_path.exists() or not caminho_path.is_dir():
                self.atualizar_log(f"ERRO: O caminho '{caminho}' não é um diretório válido.")
                return
            
            self.log_text.delete(1.0, END)
            self.executar_btn.config(state=DISABLED)
            self.atualizar_log("Iniciando organização...")

            # A chamada da lógica do core DEVE ficar aqui:
            try:
                organizar(
                    caminho_origem=caminho_path,
                    mapa_extensoes=self.mapa_extensoes,
                    modo_simulacao=self.simular_var.get(),
                    callback=self.atualizar_log,
                    categorias_habilitadas=self.categorias_habilitadas
                )
            except Exception as e:
                self.atualizar_log(f"ERRO durante a organização: {e}")
            finally:
                self.atualizar_log("Organização concluída.")
                self.executar_btn.config(state=NORMAL)

    def selecionar_pasta(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.caminho_entry.delete(0, END)
            self.caminho_entry.insert(0, pasta)

    def atualizar_log(self, mensagem):
        # Este método deve APENAS atualizar a interface de texto
        self.log_text.insert(END, mensagem + "\n")
        self.log_text.see(END)
        self.root.update_idletasks()
    

if __name__ == "__main__":
    root = Tk()
    app = OrganizadorApp(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from database import Database
from datetime import datetime, timedelta

class SistemaVendasEcoBox:
    def __init__(self):
        self.db = Database()
        self.usuario_logado = None
        
        # Configurar tema verde moderno
        self.cor_primaria = "#27ae60"
        self.cor_secundaria = "#2ecc71"
        self.cor_escura = "#145a32"
        self.cor_clara = "#d5f4e6"
        self.cor_alerta = "#e74c3c"
        self.cor_atencao = "#f39c12"
        self.cor_botao = "#000000"  # PRETO para melhor visibilidade
        self.cor_botao_hover = "#333333"
        self.cor_texto_botao = "#FFFFFF"
        
        self.root = tk.Tk()
        self.root.title("🌱 EcoBox - Sistema de Vendas")
        self.root.geometry("1400x850")
        self.root.configure(bg=self.cor_clara)
        
        # Centralizar janela
        self.root.eval('tk::PlaceWindow . center')
        
        self.setup_styles()
        self.mostrar_login()
    
    def setup_styles(self):
        """Configura os estilos da interface"""
        style = ttk.Style()
        
        # Configurar tema moderno para botões
        style.configure('Modern.TButton', 
                       background=self.cor_botao,
                       foreground='black',
                       borderwidth=0,
                       focuscolor='none',
                       font=('Arial', 10, 'bold'),
                       padding=(15, 8))
        
        style.map('Modern.TButton',
                 background=[('active', self.cor_botao_hover),
                           ('pressed', self.cor_escura)],
                 foreground=[('pressed', self.cor_texto_botao),
                           ('active', self.cor_texto_botao)])
        
        # Estilo secundário para botões
        style.configure('Secondary.TButton', 
                       background=self.cor_secundaria,
                       foreground='black',
                       borderwidth=0,
                       focuscolor='none',
                       font=('Arial', 9, 'bold'),
                       padding=(10, 5))
        
        style.map('Secondary.TButton',
                 background=[('active', self.cor_primaria),
                           ('pressed', self.cor_escura)])
        
        style.configure('Green.TFrame', background=self.cor_clara)
        style.configure('Green.TLabel', background=self.cor_clara, font=('Arial', 10))
        style.configure('Title.TLabel', background=self.cor_clara, font=('Arial', 16, 'bold'))
        
        # Configurar estilo para Treeview
        style.configure('Custom.Treeview', 
                       background='white',
                       foreground='black',
                       fieldbackground='white',
                       font=('Arial', 9))
        
        style.configure('Custom.Treeview.Heading', 
                       background=self.cor_primaria,
                       foreground='black',
                       font=('Arial', 10, 'bold'))
    
    def tem_acesso_admin(self):
        """Verifica se o usuário tem acesso de administrador"""
        return self.usuario_logado and self.usuario_logado[4] == 'admin'
    
    def limpar_tela(self):
        """Remove todos os widgets da tela"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def mostrar_login(self):
        """Exibe a tela de login"""
        self.limpar_tela()
        
        main_frame = tk.Frame(self.root, bg=self.cor_clara)
        main_frame.pack(fill='both', expand=True, padx=50, pady=50)
        
        titulo_frame = tk.Frame(main_frame, bg=self.cor_primaria, relief='raised', bd=2)
        titulo_frame.pack(fill='x', pady=(0, 30))
        
        titulo = tk.Label(titulo_frame, text="🌱 EcoBox - Sistema de Vendas", 
                         bg=self.cor_primaria, fg='white', 
                         font=('Arial', 20, 'bold'), pady=15)
        titulo.pack()
        
        login_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        login_frame.pack(pady=30, padx=100, fill='both', expand=True)
        
        subtitulo = tk.Label(login_frame, text="Acesse sua conta", 
                           bg='white', fg=self.cor_escura,
                           font=('Arial', 14, 'bold'), pady=20)
        subtitulo.pack()
        
        campos_frame = tk.Frame(login_frame, bg='white')
        campos_frame.pack(pady=30, padx=50)
        
        tk.Label(campos_frame, text="👤 Usuário:", bg='white', 
                font=('Arial', 11, 'bold')).grid(row=0, column=0, padx=10, pady=15, sticky='e')
        self.entry_usuario = ttk.Entry(campos_frame, font=('Arial', 12), width=25)
        self.entry_usuario.grid(row=0, column=1, padx=10, pady=15)
        
        tk.Label(campos_frame, text="🔒 Senha:", bg='white', 
                font=('Arial', 11, 'bold')).grid(row=1, column=0, padx=10, pady=15, sticky='e')
        self.entry_senha = ttk.Entry(campos_frame, show="•", font=('Arial', 12), width=25)
        self.entry_senha.grid(row=1, column=1, padx=10, pady=15)
        
        btn_login = ttk.Button(campos_frame, text="🚀 Entrar no Sistema", 
                              command=self.fazer_login, style='Modern.TButton')
        btn_login.grid(row=2, column=0, columnspan=2, pady=30)
        
        self.entry_senha.bind('<Return>', lambda e: self.fazer_login())
        
        rodape = tk.Label(login_frame, text="Sistema EcoBox v3.0 - Desenvolvido com ♻️", 
                         bg='white', fg=self.cor_escura, font=('Arial', 9))
        rodape.pack(side='bottom', pady=10)
        
        self.entry_usuario.focus()
    
    def fazer_login(self):
        """Realiza o login do usuário"""
        usuario = self.entry_usuario.get().lower()
        senha = self.entry_senha.get()
        
        if not usuario or not senha:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos!")
            return
        
        resultado = self.db.verify_login(usuario, senha)
        if resultado:
            self.usuario_logado = resultado
            self.mostrar_dashboard()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")
    
    def mostrar_dashboard(self):
        """Exibe o dashboard principal"""
        self.limpar_tela()
        
        header_frame = tk.Frame(self.root, bg=self.cor_primaria, relief='raised', bd=1)
        header_frame.pack(fill='x', padx=10, pady=5)
        
        nivel = " 👑 Administrador" if self.tem_acesso_admin() else " 👤 Vendedor"
        titulo_header = tk.Label(header_frame, 
                               text=f"🌱 EcoBox - Bem-vindo, {self.usuario_logado[3]}{nivel}", 
                               bg=self.cor_primaria, fg='white', 
                               font=('Arial', 14, 'bold'), pady=10)
        titulo_header.pack(side='left', padx=20)
        
        self.criar_botao_alertas_header(header_frame)
        
        btn_sair = ttk.Button(header_frame, text="🚪 Sair", 
                             command=self.sair, style='Modern.TButton')
        btn_sair.pack(side='right', padx=20)
        
        main_frame = ttk.Frame(self.root, style='Green.TFrame')
        main_frame.pack(fill='both', expand=True, padx=20, pady=15)
        
        self.criar_cards_informacoes(main_frame)
        
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True, pady=20)
        
        aba_vendas = ttk.Frame(notebook)
        notebook.add(aba_vendas, text="💰 Realizar Venda")
        self.criar_aba_vendas(aba_vendas)
        
        aba_estoque = ttk.Frame(notebook)
        notebook.add(aba_estoque, text="📦 Controle de Estoque")
        self.criar_aba_estoque(aba_estoque)
        
        aba_relatorios = ttk.Frame(notebook)
        notebook.add(aba_relatorios, text="📊 Relatórios Detalhados")
        self.criar_aba_relatorios(aba_relatorios)
        
        if self.tem_acesso_admin():
            aba_admin = ttk.Frame(notebook)
            notebook.add(aba_admin, text="⚙️ Administração")
            self.criar_aba_administracao(aba_admin)
    
    def criar_botao_alertas_header(self, parent):
        """Cria botão de alertas no header"""
        try:
            # Buscar dados atualizados
            estoque_baixo = self.db.get_estoque_baixo()
            estoque_medio = self.db.get_estoque_medio()
            
            total_alertas = len(estoque_baixo) + len(estoque_medio)
            
            if total_alertas > 0:
                cor_alerta = self.cor_alerta if estoque_baixo else self.cor_atencao
                texto_alerta = f"⚠️ {total_alertas} Alertas"
                
                btn_alertas = tk.Button(parent, text=texto_alerta, 
                                      bg=cor_alerta, fg='white', 
                                      font=('Arial', 11, 'bold'),
                                      relief='raised', bd=2,
                                      command=self.mostrar_alertas_estoque)
                btn_alertas.pack(side='right', padx=10)
        except Exception as e:
            print(f"Erro ao criar botão de alertas: {e}")
    
    def mostrar_alertas_estoque(self):
        """Mostra alertas de estoque em uma janela SIMPLES e CENTRALIZADA"""
        try:
            # Buscar dados FRESCOS do banco
            estoque_baixo = self.db.get_estoque_baixo()
            estoque_medio = self.db.get_estoque_medio()
            
            if not estoque_baixo and not estoque_medio:
                messagebox.showinfo("Estoque", "✅ Todos os produtos estão com estoque adequado!")
                return
            
            # Criar janela de alerta
            janela_alertas = tk.Toplevel(self.root)
            janela_alertas.title("🚨 Alertas de Estoque")
            janela_alertas.geometry("500x400")
            janela_alertas.configure(bg=self.cor_clara)
            janela_alertas.transient(self.root)
            janela_alertas.grab_set()
            
            # Centralizar janela na tela
            janela_alertas.update_idletasks()
            x = (self.root.winfo_screenwidth() // 2) - (500 // 2)
            y = (self.root.winfo_screenheight() // 2) - (400 // 2)
            janela_alertas.geometry(f"500x400+{x}+{y}")
            
            # Frame principal
            main_frame = tk.Frame(janela_alertas, bg=self.cor_clara)
            main_frame.pack(fill='both', expand=True, padx=15, pady=15)
            
            # Título principal
            titulo = tk.Label(main_frame, text="📊 RESUMO DE ALERTAS", 
                             bg=self.cor_clara, fg=self.cor_escura,
                             font=('Arial', 14, 'bold'))
            titulo.pack(pady=10)
            
            # Container para os alertas
            alertas_frame = tk.Frame(main_frame, bg=self.cor_clara)
            alertas_frame.pack(fill='both', expand=True)
            
            # ALERTAS CRÍTICOS - Resumido
            if estoque_baixo:
                frame_critico = tk.Frame(alertas_frame, bg=self.cor_alerta, relief='solid', bd=1)
                frame_critico.pack(fill='x', pady=5)
                
                tk.Label(frame_critico, text=f"🔴 CRÍTICO: {len(estoque_baixo)} produto(s)", 
                        bg=self.cor_alerta, fg='white', 
                        font=('Arial', 11, 'bold')).pack(pady=5)
                
                # Mostrar apenas os 3 primeiros produtos críticos (ou todos se menos que 3)
                for i, produto in enumerate(estoque_baixo[:3]):
                    try:
                        # Acesso seguro aos dados do produto
                        nome_produto = produto[1] if len(produto) > 1 else "Produto Desconhecido"
                        estoque_atual = produto[3] if len(produto) > 3 else 0
                        estoque_minimo = produto[4] if len(produto) > 4 else 0
                        falta = max(0, estoque_minimo - estoque_atual)
                        
                        texto = f"• {nome_produto}: {estoque_atual}un (falta {falta})"
                        tk.Label(frame_critico, text=texto, 
                                bg=self.cor_alerta, fg='white',
                                font=('Arial', 9)).pack(anchor='w', padx=10, pady=1)
                    except IndexError as e:
                        print(f"Erro ao processar produto crítico: {e}")
                        continue
                
                # Se houver mais produtos, mostrar contagem
                if len(estoque_baixo) > 3:
                    tk.Label(frame_critico, text=f"... e mais {len(estoque_baixo) - 3} produto(s)", 
                            bg=self.cor_alerta, fg='white',
                            font=('Arial', 9, 'italic')).pack(anchor='w', padx=10, pady=2)
            
            # ALERTAS DE ATENÇÃO - Resumido
            if estoque_medio:
                frame_atencao = tk.Frame(alertas_frame, bg=self.cor_atencao, relief='solid', bd=1)
                frame_atencao.pack(fill='x', pady=5)
                
                tk.Label(frame_atencao, text=f"🟡 ATENÇÃO: {len(estoque_medio)} produto(s)", 
                        bg=self.cor_atencao, fg='white', 
                        font=('Arial', 11, 'bold')).pack(pady=5)
                
                # Mostrar apenas os 3 primeiros produtos de atenção
                for i, produto in enumerate(estoque_medio[:3]):
                    try:
                        # Acesso seguro aos dados do produto
                        nome_produto = produto[1] if len(produto) > 1 else "Produto Desconhecido"
                        estoque_atual = produto[3] if len(produto) > 3 else 0
                        estoque_medio_valor = produto[5] if len(produto) > 5 else 0
                        falta = max(0, estoque_medio_valor - estoque_atual)
                        
                        texto = f"• {nome_produto}: {estoque_atual}un (ideal: {estoque_medio_valor})"
                        tk.Label(frame_atencao, text=texto, 
                                bg=self.cor_atencao, fg='white',
                                font=('Arial', 9)).pack(anchor='w', padx=10, pady=1)
                    except IndexError as e:
                        print(f"Erro ao processar produto de atenção: {e}")
                        continue
                
                # Se houver mais produtos, mostrar contagem
                if len(estoque_medio) > 3:
                    tk.Label(frame_atencao, text=f"... e mais {len(estoque_medio) - 3} produto(s)", 
                            bg=self.cor_atencao, fg='white',
                            font=('Arial', 9, 'italic')).pack(anchor='w', padx=10, pady=2)
            
            # RESUMO GERAL
            frame_resumo = tk.Frame(alertas_frame, bg=self.cor_primaria, relief='solid', bd=1)
            frame_resumo.pack(fill='x', pady=10)
            
            total_critico = len(estoque_baixo)
            total_atencao = len(estoque_medio)
            total_geral = total_critico + total_atencao
            
            texto_resumo = f"📈 TOTAL: {total_geral} produto(s) com alerta"
            if total_critico > 0:
                texto_resumo += f" - {total_critico} CRÍTICO(S)"
            
            tk.Label(frame_resumo, text=texto_resumo, 
                    bg=self.cor_primaria, fg='white', 
                    font=('Arial', 10, 'bold')).pack(pady=8)
            
            # RECOMENDAÇÕES
            if estoque_baixo:
                frame_recomendacao = tk.Frame(alertas_frame, bg="#8B4513", relief='solid', bd=1)
                frame_recomendacao.pack(fill='x', pady=5)
                
                recomendacao = "🚨 URGENTE: Repor produtos críticos imediatamente!"
                tk.Label(frame_recomendacao, text=recomendacao, 
                        bg="#8B4513", fg='white', 
                        font=('Arial', 9, 'bold')).pack(pady=5)
            
            elif estoque_medio:
                frame_recomendacao = tk.Frame(alertas_frame, bg="#DAA520", relief='solid', bd=1)
                frame_recomendacao.pack(fill='x', pady=5)
                
                recomendacao = "💡 RECOMENDADO: Planejar reposição para os próximos dias"
                tk.Label(frame_recomendacao, text=recomendacao, 
                        bg="#DAA520", fg='white', 
                        font=('Arial', 9, 'bold')).pack(pady=5)
            
            # Botão fechar
            btn_frame = tk.Frame(main_frame, bg=self.cor_clara)
            btn_frame.pack(fill='x', pady=10)
            
            btn_fechar = ttk.Button(btn_frame, text="✅ Entendi - Fechar", 
                                   command=janela_alertas.destroy, style='Modern.TButton')
            btn_fechar.pack(pady=5)
            
            # Botão para ver detalhes completos (opcional)
            if total_geral > 3:
                btn_detalhes = ttk.Button(btn_frame, text="📋 Ver Lista Completa", 
                                         command=lambda: self.mostrar_detalhes_completos(estoque_baixo, estoque_medio),
                                         style='Secondary.TButton')
                btn_detalhes.pack(pady=2)
                
        except Exception as e:
            print(f"ERRO em mostrar_alertas_estoque: {e}")
            messagebox.showerror("Erro", f"Erro ao carregar alertas: {str(e)}")

    def mostrar_detalhes_completos(self, estoque_baixo, estoque_medio):
        """Mostra detalhes completos em uma nova janela (para muitos produtos)"""
        janela_detalhes = tk.Toplevel(self.root)
        janela_detalhes.title("📋 Lista Completa de Alertas")
        janela_detalhes.geometry("600x500")
        janela_detalhes.configure(bg=self.cor_clara)
        janela_detalhes.transient(self.root)
        janela_detalhes.grab_set()
        
        # Centralizar
        janela_detalhes.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.root.winfo_screenheight() // 2) - (500 // 2)
        janela_detalhes.geometry(f"600x500+{x}+{y}")
        
        main_frame = tk.Frame(janela_detalhes, bg=self.cor_clara)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(main_frame, text="📋 LISTA COMPLETA DE ALERTAS", 
                bg=self.cor_clara, fg=self.cor_escura,
                font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Container com scroll
        container = tk.Frame(main_frame, bg=self.cor_clara)
        container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(container, bg=self.cor_clara)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.cor_clara)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Produtos críticos
        if estoque_baixo:
            tk.Label(scrollable_frame, text="🔴 PRODUTOS CRÍTICOS", 
                    bg=self.cor_clara, fg=self.cor_alerta,
                    font=('Arial', 12, 'bold')).pack(anchor='w', pady=10)
            
            for produto in estoque_baixo:
                try:
                    nome = produto[1] if len(produto) > 1 else "Produto Desconhecido"
                    estoque = produto[3] if len(produto) > 3 else 0
                    minimo = produto[4] if len(produto) > 4 else 0
                    falta = minimo - estoque
                    
                    texto = f"• {nome}: {estoque} unidades (mínimo: {minimo}) - FALTAM {falta}"
                    tk.Label(scrollable_frame, text=texto, 
                            bg=self.cor_clara, fg=self.cor_alerta,
                            font=('Arial', 9, 'bold')).pack(anchor='w', padx=10, pady=1)
                except IndexError as e:
                    print(f"Erro ao processar produto crítico em detalhes: {e}")
                    continue
        
        # Produtos com atenção
        if estoque_medio:
            tk.Label(scrollable_frame, text="🟡 PRODUTOS COM ATENÇÃO", 
                    bg=self.cor_clara, fg=self.cor_atencao,
                    font=('Arial', 12, 'bold')).pack(anchor='w', pady=10)
            
            for produto in estoque_medio:
                try:
                    nome = produto[1] if len(produto) > 1 else "Produto Desconhecido"
                    estoque = produto[3] if len(produto) > 3 else 0
                    medio = produto[5] if len(produto) > 5 else 0
                    falta = medio - estoque
                    
                    texto = f"• {nome}: {estoque} unidades (ideal: {medio}) - FALTAM {falta}"
                    tk.Label(scrollable_frame, text=texto, 
                            bg=self.cor_clara, fg=self.cor_atencao,
                            font=('Arial', 9)).pack(anchor='w', padx=10, pady=1)
                except IndexError as e:
                    print(f"Erro ao processar produto de atenção em detalhes: {e}")
                    continue
        
        # Botão fechar
        btn_fechar = ttk.Button(main_frame, text="✅ Fechar", 
                               command=janela_detalhes.destroy, style='Modern.TButton')
        btn_fechar.pack(pady=10)
    
    def criar_cards_informacoes(self, parent):
        """Cria os cards informativos do dashboard"""
        cards_frame = ttk.Frame(parent, style='Green.TFrame')
        cards_frame.pack(fill='x', pady=10)
        
        try:
            saldo = self.db.get_saldo_8pip()
            total_hoje = self.db.get_total_vendas_hoje()
            estoque_baixo = self.db.get_estoque_baixo()
            estoque_medio = self.db.get_estoque_medio()
            
            # Card Saldo 8PIP
            card1 = tk.Frame(cards_frame, bg=self.cor_primaria, relief='raised', bd=2)
            card1.pack(side='left', padx=8, fill='x', expand=True)
            tk.Label(card1, text="💰 Banco 8PIP", bg=self.cor_primaria, 
                     fg='white', font=('Arial', 12, 'bold')).pack(pady=8)
            tk.Label(card1, text=f"R$ {saldo:,.2f}", bg=self.cor_primaria,
                     fg='white', font=('Arial', 16, 'bold')).pack(pady=8)
            
            # Card Vendas Hoje
            card2 = tk.Frame(cards_frame, bg=self.cor_secundaria, relief='raised', bd=2)
            card2.pack(side='left', padx=8, fill='x', expand=True)
            tk.Label(card2, text="📈 Vendas Hoje", bg=self.cor_secundaria,
                     fg='white', font=('Arial', 12, 'bold')).pack(pady=8)
            tk.Label(card2, text=f"R$ {total_hoje:,.2f}", bg=self.cor_secundaria,
                     fg='white', font=('Arial', 16, 'bold')).pack(pady=8)
            
            # Card Alertas
            total_alertas = len(estoque_baixo) + len(estoque_medio)
            cor_alerta = self.cor_alerta if estoque_baixo else self.cor_atencao if estoque_medio else self.cor_escura
            card3 = tk.Frame(cards_frame, bg=cor_alerta, relief='raised', bd=2)
            card3.pack(side='left', padx=8, fill='x', expand=True)
            
            texto_alerta = "⚠️ Alertas Estoque"
            if estoque_baixo:
                texto_alerta = "🔴 Estoque Crítico"
            elif estoque_medio:
                texto_alerta = "🟡 Estoque Médio"
            else:
                texto_alerta = "✅ Estoque OK"
                
            tk.Label(card3, text=texto_alerta, bg=cor_alerta,
                     fg='white', font=('Arial', 12, 'bold')).pack(pady=8)
            alert_text = f"{total_alertas} produtos" if total_alertas > 0 else "Tudo OK"
            tk.Label(card3, text=alert_text, bg=cor_alerta,
                     fg='white', font=('Arial', 14, 'bold')).pack(pady=8)
        
        except Exception as e:
            print(f"Erro ao criar cards informativos: {e}")
    
    def criar_aba_vendas(self, parent):
        """Cria a aba de vendas"""
        selecao_frame = tk.Frame(parent, bg=self.cor_clara)
        selecao_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(selecao_frame, text="🛒 Selecione o Produto:", 
                bg=self.cor_clara, font=('Arial', 12, 'bold')).grid(row=0, column=0, sticky='w', pady=10)
        
        self.produto_var = tk.StringVar()
        produtos = self.db.get_produtos()
        nomes_produtos = [f"{p[1]} - R$ {p[2]:.2f}" for p in produtos]
        
        self.combo_produtos = ttk.Combobox(selecao_frame, textvariable=self.produto_var, 
                                          values=nomes_produtos, state="readonly", 
                                          font=('Arial', 11), width=35)
        self.combo_produtos.grid(row=0, column=1, padx=15, pady=10)
        self.combo_produtos.bind('<<ComboboxSelected>>', self.atualizar_info_produto)
        
        self.info_frame = tk.Frame(selecao_frame, bg=self.cor_clara)
        self.info_frame.grid(row=1, column=0, columnspan=2, pady=15, sticky='w')
        
        tk.Label(selecao_frame, text="🔢 Quantidade:", 
                bg=self.cor_clara, font=('Arial', 11, 'bold')).grid(row=2, column=0, sticky='w', pady=15)
        self.quantidade_var = tk.StringVar(value="1")
        self.spin_quantidade = ttk.Spinbox(selecao_frame, from_=1, to=100, 
                                          textvariable=self.quantidade_var, 
                                          font=('Arial', 11), width=12)
        self.spin_quantidade.grid(row=2, column=1, sticky='w', padx=15, pady=15)
        
        btn_vender = ttk.Button(selecao_frame, text="✅ Realizar Venda", 
                               command=self.realizar_venda, style='Modern.TButton')
        btn_vender.grid(row=3, column=0, columnspan=2, pady=25)
    
    def atualizar_info_produto(self, event=None):
        """Atualiza as informações do produto selecionado"""
        for widget in self.info_frame.winfo_children():
            widget.destroy()
        
        produto_selecionado = self.combo_produtos.get()
        if produto_selecionado:
            produtos = self.db.get_produtos()
            produto_index = self.combo_produtos.current()
            produto = produtos[produto_index]
            
            if produto[3] <= produto[4]:
                cor_estoque = self.cor_alerta
                status = "CRÍTICO"
            elif produto[3] <= produto[5]:
                cor_estoque = self.cor_atencao
                status = "MÉDIO"
            else:
                cor_estoque = "green"
                status = "OK"
            
            info_text = f"""
📦 Estoque Disponível: {produto[3]} unidades
💰 Preço Unitário: R$ {produto[2]:.2f}
⚡ Estoque Mínimo: {produto[4]} unidades
📊 Estoque Médio: {produto[5]} unidades
🎯 Status: {status}
            """
            
            info_label = tk.Label(self.info_frame, text=info_text, 
                                bg=self.cor_clara, fg=cor_estoque,
                                font=('Arial', 10, 'bold'), justify='left')
            info_label.pack(anchor='w')
    
    def realizar_venda(self):
        """Realiza uma venda"""
        produto_selecionado = self.combo_produtos.get()
        quantidade = self.quantidade_var.get()
        
        if not produto_selecionado:
            messagebox.showerror("Erro", "Selecione um produto!")
            return
        
        try:
            quantidade = int(quantidade)
            if quantidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Quantidade inválida!")
            return
        
        produtos = self.db.get_produtos()
        produto_index = self.combo_produtos.current()
        produto_id = produtos[produto_index][0]
        
        sucesso, mensagem = self.db.registrar_venda(produto_id, quantidade, self.usuario_logado[0])
        
        if sucesso:
            messagebox.showinfo("Sucesso", f"✅ {mensagem}")
            self.quantidade_var.set("1")
            self.atualizar_info_produto()
            self.mostrar_dashboard()
        else:
            messagebox.showerror("Erro", f"❌ {mensagem}")
    
    def criar_aba_estoque(self, parent):
        """Cria a aba de estoque com sub-abas"""
        notebook_estoque = ttk.Notebook(parent)
        notebook_estoque.pack(fill='both', expand=True, padx=10, pady=10)
        
        aba_consulta = ttk.Frame(notebook_estoque)
        notebook_estoque.add(aba_consulta, text="📋 Consulta Estoque")
        self.criar_aba_consulta_estoque(aba_consulta)
        
        if self.tem_acesso_admin():
            aba_entrada = ttk.Frame(notebook_estoque)
            notebook_estoque.add(aba_entrada, text="📥 Entrada de Estoque")
            self.criar_aba_entrada_estoque(aba_entrada)
            
            aba_historico = ttk.Frame(notebook_estoque)
            notebook_estoque.add(aba_historico, text="📈 Histórico Entradas")
            self.criar_aba_historico_entradas(aba_historico)
    
    def criar_aba_consulta_estoque(self, parent):
        """Cria a aba de consulta de estoque"""
        container = tk.Frame(parent, bg=self.cor_clara)
        container.pack(fill='both', expand=True)
        
        columns = ('ID', 'Produto', 'Preço Venda', 'Custo', 'Estoque', 'Estoque Mínimo', 'Estoque Médio', 'Status')
        tree = ttk.Treeview(container, columns=columns, show='headings', height=15, style='Custom.Treeview')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=110)
        
        v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
        h_scrollbar = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        produtos = self.db.get_produtos()
        for produto in produtos:
            if produto[3] <= produto[4]:
                status = "🔴 CRÍTICO"
            elif produto[3] <= produto[5]:
                status = "🟡 MÉDIO"
            else:
                status = "✅ OK"
                
            tree.insert('', 'end', values=(
                produto[0], produto[1], f"R$ {produto[2]:.2f}", 
                f"R$ {produto[6]:.2f}", produto[3], produto[4], produto[5], status
            ))
    
    def criar_aba_entrada_estoque(self, parent):
        """Cria a aba para entrada de estoque"""
        main_container = tk.Frame(parent, bg=self.cor_clara)
        main_container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(main_container, bg=self.cor_clara)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.cor_clara)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        form_frame = tk.Frame(scrollable_frame, bg=self.cor_clara)
        form_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(form_frame, text="📥 Registrar Entrada de Estoque", 
                bg=self.cor_clara, font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=15)
        
        tk.Label(form_frame, text="📦 Produto:", bg=self.cor_clara, 
                font=('Arial', 11, 'bold')).grid(row=1, column=0, sticky='w', pady=8)
        self.entrada_produto_var = tk.StringVar()
        produtos = self.db.get_produtos()
        nomes_produtos = [p[1] for p in produtos]
        
        self.combo_entrada_produto = ttk.Combobox(form_frame, textvariable=self.entrada_produto_var, 
                                                 values=nomes_produtos, state="readonly", 
                                                 font=('Arial', 11), width=30)
        self.combo_entrada_produto.grid(row=1, column=1, padx=15, pady=8)
        
        tk.Label(form_frame, text="🔢 Quantidade:", bg=self.cor_clara,
                font=('Arial', 11, 'bold')).grid(row=2, column=0, sticky='w', pady=8)
        self.entrada_quantidade_var = tk.StringVar(value="1")
        self.spin_entrada_quantidade = ttk.Spinbox(form_frame, from_=1, to=1000, 
                                                  textvariable=self.entrada_quantidade_var, 
                                                  font=('Arial', 11), width=12)
        self.spin_entrada_quantidade.grid(row=2, column=1, sticky='w', padx=15, pady=8)
        
        tk.Label(form_frame, text="💰 Custo Unitário (R$):", bg=self.cor_clara,
                font=('Arial', 11, 'bold')).grid(row=3, column=0, sticky='w', pady=8)
        self.entrada_custo_var = tk.StringVar()
        self.entry_custo = ttk.Entry(form_frame, textvariable=self.entrada_custo_var, 
                                    font=('Arial', 11), width=15)
        self.entry_custo.grid(row=3, column=1, sticky='w', padx=15, pady=8)
        
        tk.Label(form_frame, text="🏢 Fornecedor:", bg=self.cor_clara,
                font=('Arial', 11, 'bold')).grid(row=4, column=0, sticky='w', pady=8)
        self.entrada_fornecedor_var = tk.StringVar()
        fornecedores = self.db.get_fornecedores()
        nomes_fornecedores = [f[1] for f in fornecedores]
        self.combo_fornecedor = ttk.Combobox(form_frame, textvariable=self.entrada_fornecedor_var, 
                                            values=nomes_fornecedores, 
                                            font=('Arial', 11), width=30)
        self.combo_fornecedor.grid(row=4, column=1, padx=15, pady=8)
        
        tk.Label(form_frame, text="📄 Nota Fiscal:", bg=self.cor_clara,
                font=('Arial', 11, 'bold')).grid(row=5, column=0, sticky='w', pady=8)
        self.entrada_nota_fiscal_var = tk.StringVar()
        self.entry_nota_fiscal = ttk.Entry(form_frame, textvariable=self.entrada_nota_fiscal_var, 
                                          font=('Arial', 11), width=20)
        self.entry_nota_fiscal.grid(row=5, column=1, sticky='w', padx=15, pady=8)
        
        botoes_frame = tk.Frame(form_frame, bg=self.cor_clara)
        botoes_frame.grid(row=6, column=0, columnspan=2, pady=25)
        
        btn_salvar = ttk.Button(botoes_frame, text="💾 Salvar Entrada", 
                               command=self.registrar_entrada_estoque, style='Modern.TButton')
        btn_salvar.pack(side='left', padx=10)
        
        btn_limpar = ttk.Button(botoes_frame, text="🗑️ Limpar Campos", 
                               command=self.limpar_campos_entrada, style='Modern.TButton')
        btn_limpar.pack(side='left', padx=10)
    
    def limpar_campos_entrada(self):
        """Limpa todos os campos de entrada de estoque"""
        self.entrada_produto_var.set("")
        self.entrada_quantidade_var.set("1")
        self.entrada_custo_var.set("")
        self.entrada_fornecedor_var.set("")
        self.entrada_nota_fiscal_var.set("")
    
    def registrar_entrada_estoque(self):
        """Registra uma entrada de estoque"""
        produto_nome = self.entrada_produto_var.get()
        quantidade = self.entrada_quantidade_var.get()
        custo = self.entrada_custo_var.get()
        fornecedor = self.entrada_fornecedor_var.get()
        nota_fiscal = self.entrada_nota_fiscal_var.get()
        
        if not all([produto_nome, quantidade, custo]):
            messagebox.showerror("Erro", "Preencha produto, quantidade e custo!")
            return
        
        try:
            quantidade = int(quantidade)
            custo = float(custo)
            if quantidade <= 0 or custo <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Quantidade e custo devem ser números positivos!")
            return
        
        produtos = self.db.get_produtos()
        produto_id = None
        for produto in produtos:
            if produto[1] == produto_nome:
                produto_id = produto[0]
                break
        
        if not produto_id:
            messagebox.showerror("Erro", "Produto não encontrado!")
            return
        
        sucesso, mensagem = self.db.registrar_entrada_estoque(
            produto_id, quantidade, custo, self.usuario_logado[0], fornecedor, nota_fiscal
        )
        
        if sucesso:
            messagebox.showinfo("Sucesso", f"✅ {mensagem}")
            self.limpar_campos_entrada()
            self.mostrar_dashboard()
        else:
            messagebox.showerror("Erro", f"❌ {mensagem}")
    
    def criar_aba_historico_entradas(self, parent):
        """Cria a aba de histórico de entradas"""
        container = tk.Frame(parent, bg=self.cor_clara)
        container.pack(fill='both', expand=True)
        
        columns = ('Data', 'Produto', 'Quantidade', 'Custo Total', 'Fornecedor', 'Usuário')
        tree = ttk.Treeview(container, columns=columns, show='headings', height=15, style='Custom.Treeview')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
        h_scrollbar = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        entradas = self.db.get_entradas_estoque(30)
        for entrada in entradas:
            tree.insert('', 'end', values=entrada)
    
    def criar_aba_relatorios(self, parent):
        """Cria a aba de relatórios"""
        notebook_relatorios = ttk.Notebook(parent)
        notebook_relatorios.pack(fill='both', expand=True, padx=10, pady=10)
        
        aba_vendas_dia = ttk.Frame(notebook_relatorios)
        notebook_relatorios.add(aba_vendas_dia, text="📅 Vendas do Dia")
        self.criar_aba_vendas_dia(aba_vendas_dia)
        
        aba_periodo = ttk.Frame(notebook_relatorios)
        notebook_relatorios.add(aba_periodo, text="📊 Relatório por Período")
        self.criar_aba_relatorio_periodo_completo(aba_periodo)
    
    def criar_aba_vendas_dia(self, parent):
        """Cria a aba de vendas do dia"""
        container = tk.Frame(parent, bg=self.cor_clara)
        container.pack(fill='both', expand=True)
        
        columns = ('Produto', 'Quantidade', 'Valor Total', 'Vendedor', 'Data/Hora')
        tree = ttk.Treeview(container, columns=columns, show='headings', height=15, style='Custom.Treeview')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=140)
        
        v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
        h_scrollbar = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        vendas = self.db.get_vendas_hoje()
        for venda in vendas:
            tree.insert('', 'end', values=venda)
    
    def criar_aba_relatorio_periodo_completo(self, parent):
        """Cria a aba de relatório por período"""
        filtros_frame = tk.Frame(parent, bg=self.cor_clara)
        filtros_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(filtros_frame, text="📅 Gerar Relatório por Período", 
                bg=self.cor_clara, font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=5, pady=10)
        
        tk.Label(filtros_frame, text="Data Início (YYYY-MM-DD):", 
                bg=self.cor_clara, font=('Arial', 11, 'bold')).grid(row=1, column=0, padx=5, pady=8)
        self.data_inicio_entry = ttk.Entry(filtros_frame, font=('Arial', 11), width=12)
        self.data_inicio_entry.insert(0, (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d'))
        self.data_inicio_entry.grid(row=1, column=1, padx=5, pady=8)
        
        tk.Label(filtros_frame, text="Data Fim (YYYY-MM-DD):", 
                bg=self.cor_clara, font=('Arial', 11, 'bold')).grid(row=1, column=2, padx=5, pady=8)
        self.data_fim_entry = ttk.Entry(filtros_frame, font=('Arial', 11), width=12)
        self.data_fim_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.data_fim_entry.grid(row=1, column=3, padx=5, pady=8)
        
        btn_gerar = ttk.Button(filtros_frame, text="📈 Gerar Relatório Completo", 
                              command=self.gerar_relatorio_periodo_completo, style='Modern.TButton')
        btn_gerar.grid(row=1, column=4, padx=15, pady=8)
        
        self.resultados_container = tk.Frame(parent, bg=self.cor_clara)
        self.resultados_container.pack(fill='both', expand=True, padx=20, pady=10)
    
    def gerar_relatorio_periodo_completo(self):
        """Gera relatório completo por período"""
        for widget in self.resultados_container.winfo_children():
            widget.destroy()
        
        data_inicio = self.data_inicio_entry.get()
        data_fim = self.data_fim_entry.get()
        
        try:
            datetime.strptime(data_inicio, '%Y-%m-%d')
            datetime.strptime(data_fim, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Erro", "Formato de data inválido! Use YYYY-MM-DD")
            return
        
        main_container = tk.Frame(self.resultados_container, bg=self.cor_clara)
        main_container.pack(fill='both', expand=True)
        
        content_frame = tk.Frame(main_container, bg=self.cor_clara)
        content_frame.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(content_frame, bg=self.cor_clara)
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.cor_clara)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        tk.Label(scrollable_frame, text=f"📊 RELATÓRIO DETALHADO - {data_inicio} a {data_fim}", 
                bg=self.cor_clara, font=('Arial', 16, 'bold'), fg=self.cor_escura).pack(pady=15)
        
        vendas_produto = self.db.get_relatorio_vendas_periodo(data_inicio, data_fim)
        logs_periodo = self.db.get_logs_periodo(data_inicio, data_fim)
        
        columns_vendas = ('Produto', 'Quantidade Vendida', 'Receita Total', 'Vendedor', 'Última Venda')
        tree_vendas = ttk.Treeview(scrollable_frame, columns=columns_vendas, show='headings', height=8, style='Custom.Treeview')
        
        for col in columns_vendas:
            tree_vendas.heading(col, text=col)
            tree_vendas.column(col, width=150)
        
        tree_vendas.pack(fill='x', padx=10, pady=10)
        
        total_receita = 0
        total_quantidade = 0
        for venda in vendas_produto:
            tree_vendas.insert('', 'end', values=(
                venda[0], venda[1], f"R$ {venda[2]:,.2f}", venda[3], venda[4]
            ))
            total_quantidade += venda[1]
            total_receita += venda[2]
        
        lucro_info = self.db.get_lucro_periodo(data_inicio, data_fim)
        
        resumo_frame = tk.Frame(scrollable_frame, bg=self.cor_clara, relief='raised', bd=1)
        resumo_frame.pack(fill='x', padx=10, pady=15)
        
        tk.Label(resumo_frame, text="💰 RESUMO FINANCEIRO", 
                bg=self.cor_primaria, fg='white', font=('Arial', 14, 'bold')).pack(fill='x', pady=5)
        
        resumo_text = f"""
📅 Período: {data_inicio} a {data_fim}
📦 Total de Vendas: {total_quantidade} unidades
💵 Receita Total: R$ {total_receita:,.2f}
        """
        
        if lucro_info and lucro_info[0]:
            resumo_text += f"""
💸 Custo Total: R$ {lucro_info[1]:,.2f}
💰 Lucro Total: R$ {lucro_info[2]:,.2f}
📈 Margem de Lucro: {(lucro_info[2]/lucro_info[0]*100 if lucro_info[0] > 0 else 0):.1f}%
            """
        
        tk.Label(resumo_frame, text=resumo_text, bg='white', 
                font=('Arial', 11, 'bold'), justify='left').pack(padx=10, pady=10)
        
        tk.Label(scrollable_frame, text="📋 LOGS DO SISTEMA - AÇÕES REALIZADAS", 
                bg=self.cor_clara, font=('Arial', 14, 'bold'), fg=self.cor_escura).pack(pady=15)
        
        columns_logs = ('Data/Hora', 'Usuário', 'Ação', 'Detalhes')
        tree_logs = ttk.Treeview(scrollable_frame, columns=columns_logs, show='headings', height=10, style='Custom.Treeview')
        
        for col in columns_logs:
            tree_logs.heading(col, text=col)
            tree_logs.column(col, width=150)
        
        tree_logs.pack(fill='x', padx=10, pady=10)
        
        for log in logs_periodo:
            tree_logs.insert('', 'end', values=log)
    
    def criar_aba_administracao(self, parent):
        """Cria a aba de administração"""
        notebook_admin = ttk.Notebook(parent)
        notebook_admin.pack(fill='both', expand=True, padx=10, pady=10)
        
        aba_produtos = ttk.Frame(notebook_admin)
        notebook_admin.add(aba_produtos, text="🛍️ Gerenciar Produtos")
        self.criar_aba_gerenciar_produtos(aba_produtos)
        
        aba_fornecedores = ttk.Frame(notebook_admin)
        notebook_admin.add(aba_fornecedores, text="🏢 Fornecedores")
        self.criar_aba_fornecedores(aba_fornecedores)
    
    def criar_aba_gerenciar_produtos(self, parent):
        """Cria a aba para gerenciar produtos"""
        main_container = tk.Frame(parent, bg=self.cor_clara)
        main_container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(main_container, bg=self.cor_clara)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.cor_clara)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        lista_frame = tk.Frame(scrollable_frame, bg=self.cor_clara)
        lista_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('ID', 'Nome', 'Preço', 'Custo', 'Estoque', 'Estoque Mínimo', 'Estoque Médio')
        self.tree_produtos = ttk.Treeview(lista_frame, columns=columns, show='headings', height=8, style='Custom.Treeview')
        
        for col in columns:
            self.tree_produtos.heading(col, text=col)
            self.tree_produtos.column(col, width=100)
        
        self.tree_produtos.pack(side='left', fill='both', expand=True)
        
        tree_scrollbar = ttk.Scrollbar(lista_frame, orient="vertical", command=self.tree_produtos.yview)
        self.tree_produtos.configure(yscrollcommand=tree_scrollbar.set)
        tree_scrollbar.pack(side='right', fill='y')
        
        edicao_frame = tk.Frame(scrollable_frame, bg=self.cor_clara, relief='raised', bd=1)
        edicao_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(edicao_frame, text="✏️ Editar Produto Selecionado", 
                bg=self.cor_clara, font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=4, pady=10)
        
        tk.Label(edicao_frame, text="Nome:", bg=self.cor_clara,
                font=('Arial', 10, 'bold')).grid(row=1, column=0, padx=5, pady=5)
        self.edit_nome = ttk.Entry(edicao_frame, font=('Arial', 10), width=20)
        self.edit_nome.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(edicao_frame, text="Preço R$:", bg=self.cor_clara,
                font=('Arial', 10, 'bold')).grid(row=1, column=2, padx=5, pady=5)
        self.edit_preco = ttk.Entry(edicao_frame, font=('Arial', 10), width=10)
        self.edit_preco.grid(row=1, column=3, padx=5, pady=5)
        
        tk.Label(edicao_frame, text="Custo R$:", bg=self.cor_clara,
                font=('Arial', 10, 'bold')).grid(row=2, column=0, padx=5, pady=5)
        self.edit_custo = ttk.Entry(edicao_frame, font=('Arial', 10), width=10)
        self.edit_custo.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(edicao_frame, text="Estoque Mínimo:", bg=self.cor_clara,
                font=('Arial', 10, 'bold')).grid(row=2, column=2, padx=5, pady=5)
        self.edit_estoque_min = ttk.Entry(edicao_frame, font=('Arial', 10), width=10)
        self.edit_estoque_min.grid(row=2, column=3, padx=5, pady=5)
        
        tk.Label(edicao_frame, text="Estoque Médio:", bg=self.cor_clara,
                font=('Arial', 10, 'bold')).grid(row=3, column=0, padx=5, pady=5)
        self.edit_estoque_medio = ttk.Entry(edicao_frame, font=('Arial', 10), width=10)
        self.edit_estoque_medio.grid(row=3, column=1, padx=5, pady=5)
        
        btn_salvar = ttk.Button(edicao_frame, text="💾 Salvar Alterações", 
                               command=self.atualizar_produto, style='Modern.TButton')
        btn_salvar.grid(row=3, column=2, columnspan=2, pady=15)
        
        self.carregar_produtos_edicao()
        self.tree_produtos.bind('<<TreeviewSelect>>', self.selecionar_produto_edicao)
    
    def carregar_produtos_edicao(self):
        """Carrega produtos para edição"""
        for item in self.tree_produtos.get_children():
            self.tree_produtos.delete(item)
        
        produtos = self.db.get_produtos()
        for produto in produtos:
            self.tree_produtos.insert('', 'end', values=produto[:7])
    
    def selecionar_produto_edicao(self, event):
        """Seleciona produto para edição"""
        selection = self.tree_produtos.selection()
        if selection:
            item = self.tree_produtos.item(selection[0])
            valores = item['values']
            
            self.edit_nome.delete(0, tk.END)
            self.edit_nome.insert(0, valores[1])
            
            self.edit_preco.delete(0, tk.END)
            self.edit_preco.insert(0, str(valores[2]))
            
            self.edit_custo.delete(0, tk.END)
            self.edit_custo.insert(0, str(valores[3]))
            
            self.edit_estoque_min.delete(0, tk.END)
            self.edit_estoque_min.insert(0, str(valores[5]))
            
            self.edit_estoque_medio.delete(0, tk.END)
            self.edit_estoque_medio.insert(0, str(valores[6]))
    
    def atualizar_produto(self):
        """Atualiza produto no banco de dados"""
        selection = self.tree_produtos.selection()
        if not selection:
            messagebox.showerror("Erro", "Selecione um produto para editar!")
            return
        
        item = self.tree_produtos.item(selection[0])
        produto_id = item['values'][0]
        
        try:
            nome = self.edit_nome.get()
            preco = float(self.edit_preco.get())
            custo = float(self.edit_custo.get())
            estoque_min = int(self.edit_estoque_min.get())
            estoque_medio = int(self.edit_estoque_medio.get())
            
            if not nome or preco <= 0 or custo <= 0 or estoque_min < 0 or estoque_medio < estoque_min:
                raise ValueError
                
        except ValueError:
            messagebox.showerror("Erro", "Preencha todos os campos corretamente!\nO estoque médio deve ser maior que o mínimo.")
            return
        
        sucesso = self.db.atualizar_produto(produto_id, nome, preco, estoque_min, estoque_medio, custo, self.usuario_logado[0])
        if sucesso:
            messagebox.showinfo("Sucesso", "✅ Produto atualizado com sucesso!")
            self.carregar_produtos_edicao()
        else:
            messagebox.showerror("Erro", "❌ Erro ao atualizar produto!")
    
    def criar_aba_fornecedores(self, parent):
        """Cria a aba de fornecedores"""
        container = tk.Frame(parent, bg=self.cor_clara)
        container.pack(fill='both', expand=True)
        
        columns = ('ID', 'Nome', 'Contato', 'Telefone', 'Email')
        tree = ttk.Treeview(container, columns=columns, show='headings', height=15, style='Custom.Treeview')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
        h_scrollbar = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        fornecedores = self.db.get_fornecedores()
        for fornecedor in fornecedores:
            tree.insert('', 'end', values=fornecedor[:5])
    
    def sair(self):
        """Fecha o sistema"""
        if messagebox.askyesno("Sair", "Deseja realmente sair do sistema?\n\nTodos os dados estão salvos automaticamente."):
            self.root.destroy()
    
    def run(self):
        """Inicia a aplicação"""
        self.root.mainloop()

if __name__ == "__main__":
    app = SistemaVendasEcoBox()
    app.run()
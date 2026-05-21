import sqlite3
import hashlib
from datetime import datetime, timedelta
import os

class Database:
    def __init__(self):
        # NÃO remove mais o banco existente - mantém os dados
        self.conn = sqlite3.connect('ecobox_vendas.db', check_same_thread=False)
        self.create_tables()
        
    def create_tables(self):
        cursor = self.conn.cursor()
        
        # Tabela de usuários COM nivel_acesso
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                nome TEXT NOT NULL,
                nivel_acesso TEXT DEFAULT 'vendedor'
            )
        ''')
        
        # Tabela de produtos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL,
                estoque_minimo INTEGER DEFAULT 10,
                estoque_medio INTEGER DEFAULT 30,
                custo REAL NOT NULL,
                ativo INTEGER DEFAULT 1
            )
        ''')
        
        # Tabela de vendas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER NOT NULL,
                valor_total REAL NOT NULL,
                data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                usuario_id INTEGER,
                FOREIGN KEY (produto_id) REFERENCES produtos (id),
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Tabela de entradas de estoque
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS entradas_estoque (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER NOT NULL,
                custo_total REAL NOT NULL,
                data_entrada TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                usuario_id INTEGER,
                fornecedor TEXT,
                nota_fiscal TEXT,
                FOREIGN KEY (produto_id) REFERENCES produtos (id),
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Tabela do banco 8PIP
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS banco_8pip (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                saldo REAL NOT NULL DEFAULT 0,
                ultima_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de fornecedores
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fornecedores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                contato TEXT,
                telefone TEXT,
                email TEXT,
                ativo INTEGER DEFAULT 1
            )
        ''')
        
        # Tabela de logs do sistema
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs_sistema (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER,
                acao TEXT NOT NULL,
                detalhes TEXT,
                data_log TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        self.conn.commit()
        self.populate_initial_data()
    
    def populate_initial_data(self):
        cursor = self.conn.cursor()
        
        # Verificar se já existem usuários para não duplicar
        cursor.execute('SELECT COUNT(*) FROM usuarios')
        if cursor.fetchone()[0] == 0:
            # Inserir usuários (adicionando admin)
            usuarios = [
                ('douglas', self.hash_password('12345'), 'Douglas', 'admin'),
                ('estevao', self.hash_password('12345'), 'Estevão', 'vendedor'),
                ('caique', self.hash_password('12345'), 'Caique', 'vendedor'),
                ('mariana', self.hash_password('12345'), 'Mariana', 'admin'),
                ('rafael', self.hash_password('12345'), 'Rafael', 'vendedor')
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO usuarios (username, password, nome, nivel_acesso) 
                VALUES (?, ?, ?, ?)
            ''', usuarios)
        
        # Verificar se já existem produtos
        cursor.execute('SELECT COUNT(*) FROM produtos')
        if cursor.fetchone()[0] == 0:
            # Inserir produtos com custo e estoque médio
            produtos = [
                ('Sacola Basica', 15.00, 100, 20, 50, 8.50),
                ('EcoBox Premium', 25.00, 50, 10, 25, 15.00),
                ('EcoBox Delivery', 20.00, 75, 15, 40, 12.00),
                ('EcoBox Luxo', 40.00, 30, 5, 15, 25.00),
                ('EcoBox Industrial', 55.00, 25, 5, 12, 35.00)
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO produtos (nome, preco, estoque, estoque_minimo, estoque_medio, custo) 
                VALUES (?, ?, ?, ?, ?, ?)
            ''', produtos)
        
        # Verificar se já existem fornecedores
        cursor.execute('SELECT COUNT(*) FROM fornecedores')
        if cursor.fetchone()[0] == 0:
            # Inserir fornecedores
            fornecedores = [
                ('EcoFornecedor Brasil', 'João Silva', '(11) 9999-8888', 'joao@ecofornecedor.com'),
                ('Verde Materiais', 'Maria Santos', '(11) 7777-6666', 'vendas@verdemateriais.com'),
                ('SustentaBox', 'Carlos Oliveira', '(11) 5555-4444', 'contato@sustentabox.com')
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO fornecedores (nome, contato, telefone, email) 
                VALUES (?, ?, ?, ?)
            ''', fornecedores)
        
        # Verificar se já existe saldo no banco 8PIP
        cursor.execute('SELECT COUNT(*) FROM banco_8pip')
        if cursor.fetchone()[0] == 0:
            cursor.execute('INSERT INTO banco_8pip (saldo) VALUES (10000.00)')
        
        self.conn.commit()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_login(self, username, password):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE username = ? AND password = ?', 
                      (username, self.hash_password(password)))
        return cursor.fetchone()
    
    def get_produtos(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM produtos WHERE ativo = 1')
        return cursor.fetchall()
    
    def get_produto_by_id(self, produto_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM produtos WHERE id = ?', (produto_id,))
        return cursor.fetchone()
    
    def registrar_venda(self, produto_id, quantidade, usuario_id):
        cursor = self.conn.cursor()
        
        # Obter informações do produto
        produto = self.get_produto_by_id(produto_id)
        if not produto:
            return False, "Produto não encontrado"
        
        # Verificar estoque
        if produto[3] < quantidade:
            return False, f"Estoque insuficiente. Disponível: {produto[3]}"
        
        # Calcular valor total
        valor_total = produto[2] * quantidade
        
        # Registrar venda
        cursor.execute('''
            INSERT INTO vendas (produto_id, quantidade, valor_total, usuario_id)
            VALUES (?, ?, ?, ?)
        ''', (produto_id, quantidade, valor_total, usuario_id))
        
        # Atualizar estoque
        cursor.execute('UPDATE produtos SET estoque = estoque - ? WHERE id = ?', 
                      (quantidade, produto_id))
        
        # Atualizar saldo do banco 8PIP
        cursor.execute('UPDATE banco_8pip SET saldo = saldo + ?, ultima_atualizacao = ?', 
                      (valor_total, datetime.now()))
        
        # Registrar log
        cursor.execute('''
            INSERT INTO logs_sistema (usuario_id, acao, detalhes)
            VALUES (?, ?, ?)
        ''', (usuario_id, 'VENDA', f'Venda de {quantidade} unidades do produto ID {produto_id} - Total: R$ {valor_total:.2f}'))
        
        self.conn.commit()
        return True, "Venda registrada com sucesso!"
    
    def registrar_entrada_estoque(self, produto_id, quantidade, custo_unitario, usuario_id, fornecedor=None, nota_fiscal=None):
        cursor = self.conn.cursor()
        
        custo_total = quantidade * custo_unitario
        
        # Registrar entrada
        cursor.execute('''
            INSERT INTO entradas_estoque (produto_id, quantidade, custo_total, usuario_id, fornecedor, nota_fiscal)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (produto_id, quantidade, custo_total, usuario_id, fornecedor, nota_fiscal))
        
        # Atualizar estoque do produto
        cursor.execute('UPDATE produtos SET estoque = estoque + ? WHERE id = ?', 
                      (quantidade, produto_id))
        
        # Atualizar custo do produto (média ponderada)
        cursor.execute('SELECT custo, estoque FROM produtos WHERE id = ?', (produto_id,))
        produto = cursor.fetchone()
        
        if produto:
            custo_atual = produto[0]
            estoque_atual = produto[1] - quantidade  # Estoque antes da entrada
            
            if estoque_atual + quantidade > 0:
                novo_custo = ((custo_atual * estoque_atual) + (custo_unitario * quantidade)) / (estoque_atual + quantidade)
                cursor.execute('UPDATE produtos SET custo = ? WHERE id = ?', (novo_custo, produto_id))
        
        # Registrar log
        cursor.execute('''
            INSERT INTO logs_sistema (usuario_id, acao, detalhes)
            VALUES (?, ?, ?)
        ''', (usuario_id, 'ENTRADA_ESTOQUE', f'Entrada de {quantidade} unidades do produto ID {produto_id} - Custo: R$ {custo_total:.2f}'))
        
        self.conn.commit()
        return True, "Entrada de estoque registrada com sucesso!"
    
    def get_saldo_8pip(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT saldo FROM banco_8pip ORDER BY id DESC LIMIT 1')
        result = cursor.fetchone()
        return result[0] if result else 0
    
    def get_vendas_hoje(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT p.nome, v.quantidade, v.valor_total, u.nome, v.data_venda
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            JOIN usuarios u ON v.usuario_id = u.id
            WHERE DATE(v.data_venda) = DATE('now')
            ORDER BY v.data_venda DESC
        ''')
        return cursor.fetchall()
    
    def get_total_vendas_hoje(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT SUM(valor_total) FROM vendas WHERE DATE(data_venda) = DATE("now")')
        result = cursor.fetchone()
        return result[0] if result[0] else 0
    
    def get_entradas_estoque(self, dias=30):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT e.data_entrada, p.nome, e.quantidade, e.custo_total, e.fornecedor, u.nome
            FROM entradas_estoque e
            JOIN produtos p ON e.produto_id = p.id
            JOIN usuarios u ON e.usuario_id = u.id
            WHERE e.data_entrada >= DATE('now', ?)
            ORDER BY e.data_entrada DESC
        ''', (f'-{dias} days',))
        return cursor.fetchall()
    
    def get_estoque_baixo(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, nome, estoque, estoque_minimo FROM produtos WHERE estoque <= estoque_minimo AND ativo = 1')
        return cursor.fetchall()
    
    def get_estoque_medio(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, nome, estoque, estoque_medio FROM produtos WHERE estoque > estoque_minimo AND estoque <= estoque_medio AND ativo = 1')
        return cursor.fetchall()
    
    def get_fornecedores(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM fornecedores WHERE ativo = 1')
        return cursor.fetchall()
    
    def get_relatorio_vendas_periodo(self, data_inicio, data_fim):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT p.nome, SUM(v.quantidade) as total_vendido, SUM(v.valor_total) as total_receita,
                   u.nome as vendedor, MAX(v.data_venda) as ultima_venda
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            JOIN usuarios u ON v.usuario_id = u.id
            WHERE DATE(v.data_venda) BETWEEN ? AND ?
            GROUP BY p.id, p.nome, u.nome
            ORDER BY total_receita DESC
        ''', (data_inicio, data_fim))
        return cursor.fetchall()
    
    def get_lucro_periodo(self, data_inicio, data_fim):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT 
                SUM(v.valor_total) as receita_total,
                SUM(v.quantidade * p.custo) as custo_total,
                SUM(v.valor_total - (v.quantidade * p.custo)) as lucro_total
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE DATE(v.data_venda) BETWEEN ? AND ?
        ''', (data_inicio, data_fim))
        return cursor.fetchone()
    
    def get_logs_periodo(self, data_inicio, data_fim):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT l.data_log, u.nome, l.acao, l.detalhes
            FROM logs_sistema l
            JOIN usuarios u ON l.usuario_id = u.id
            WHERE DATE(l.data_log) BETWEEN ? AND ?
            ORDER BY l.data_log DESC
        ''', (data_inicio, data_fim))
        return cursor.fetchall()
    
    def atualizar_produto(self, produto_id, nome, preco, estoque_minimo, estoque_medio, custo, usuario_id):
        cursor = self.conn.cursor()
        cursor.execute('''
            UPDATE produtos 
            SET nome = ?, preco = ?, estoque_minimo = ?, estoque_medio = ?, custo = ?
            WHERE id = ?
        ''', (nome, preco, estoque_minimo, estoque_medio, custo, produto_id))
        
        # Registrar log
        cursor.execute('''
            INSERT INTO logs_sistema (usuario_id, acao, detalhes)
            VALUES (?, ?, ?)
        ''', (usuario_id, 'ATUALIZACAO_PRODUTO', f'Produto ID {produto_id} atualizado: {nome} - Preço: R$ {preco:.2f}'))
        
        self.conn.commit()
        return True
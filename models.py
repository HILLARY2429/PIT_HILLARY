from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Regiao(db.Model):
    __tablename__ = 'regiao'
    
    id_regiao = db.Column(db.Integer, primary_key=True)
    nome_regiao = db.Column(db.String(100), nullable=False)
    
    # Relacionamentos
    vendedores = db.relationship('Vendedor', backref='regiao', lazy=True)
    
    def __repr__(self):
        return f'<Regiao {self.nome_regiao}>'


class Vendedor(db.Model):
    __tablename__ = 'vendedor'
    
    id_vendedor = db.Column(db.Integer, primary_key=True)
    nome_vendedor = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    id_regiao = db.Column(db.Integer, db.ForeignKey('regiao.id_regiao'), nullable=False)
    
    # Relacionamentos
    clientes = db.relationship('Cliente', backref='vendedor', lazy=True)
    vendas = db.relationship('Venda', backref='vendedor', lazy=True)
    
    def __repr__(self):
        return f'<Vendedor {self.nome_vendedor}>'


class Cliente(db.Model):
    __tablename__ = 'cliente'
    
    id_cliente = db.Column(db.Integer, primary_key=True)
    nome_cliente = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(18), nullable=False, unique=True)
    endereco = db.Column(db.String(200), nullable=False)
    cidade = db.Column(db.String(100), nullable=False)
    estado = db.Column(db.String(2), nullable=False)
    id_vendedor = db.Column(db.Integer, db.ForeignKey('vendedor.id_vendedor'), nullable=False)
    
    # Relacionamentos
    vendas = db.relationship('Venda', backref='cliente', lazy=True)
    
    def __repr__(self):
        return f'<Cliente {self.nome_cliente}>'


class Medicamento(db.Model):
    __tablename__ = 'medicamento'
    
    id_medicamento = db.Column(db.Integer, primary_key=True)
    nome_comercial = db.Column(db.String(100), nullable=False)
    principio_ativo = db.Column(db.String(100), nullable=False)
    dosagem = db.Column(db.String(50), nullable=False)
    preco_custo = db.Column(db.Numeric(10, 2), nullable=False)
    preco_venda = db.Column(db.Numeric(10, 2), nullable=False)
    estoque = db.Column(db.Integer, nullable=False, default=0)
    
    # Relacionamentos
    itens_venda = db.relationship('ItemVenda', backref='medicamento', lazy=True)
    prescricoes = db.relationship('Prescricao', backref='medicamento', lazy=True)
    
    def __repr__(self):
        return f'<Medicamento {self.nome_comercial}>'


class Medico(db.Model):
    __tablename__ = 'medico'
    
    id_medico = db.Column(db.Integer, primary_key=True)
    nome_medico = db.Column(db.String(100), nullable=False)
    crm = db.Column(db.String(20), nullable=False, unique=True)
    especialidade = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    
    # Relacionamentos
    prescricoes = db.relationship('Prescricao', backref='medico', lazy=True)
    
    def __repr__(self):
        return f'<Medico {self.nome_medico}>'


class Venda(db.Model):
    __tablename__ = 'venda'
    
    id_venda = db.Column(db.Integer, primary_key=True)
    data_venda = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    valor_total = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id_cliente'), nullable=False)
    id_vendedor = db.Column(db.Integer, db.ForeignKey('vendedor.id_vendedor'), nullable=False)
    
    # Relacionamentos
    itens = db.relationship('ItemVenda', backref='venda', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Venda {self.id_venda}>'


class ItemVenda(db.Model):
    __tablename__ = 'item_venda'
    
    id_item_venda = db.Column(db.Integer, primary_key=True)
    id_venda = db.Column(db.Integer, db.ForeignKey('venda.id_venda'), nullable=False)
    id_medicamento = db.Column(db.Integer, db.ForeignKey('medicamento.id_medicamento'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    subtotal = db.Column(db.Numeric(10, 2), nullable=False)
    
    def __repr__(self):
        return f'<ItemVenda {self.id_item_venda}>'


class Prescricao(db.Model):
    __tablename__ = 'prescricao'
    
    id_prescricao = db.Column(db.Integer, primary_key=True)
    id_medico = db.Column(db.Integer, db.ForeignKey('medico.id_medico'), nullable=False)
    id_medicamento = db.Column(db.Integer, db.ForeignKey('medicamento.id_medicamento'), nullable=False)
    data_registro = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Prescricao {self.id_prescricao}>'

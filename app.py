from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, Regiao, Vendedor, Cliente, Medicamento, Medico, Venda, ItemVenda, Prescricao
from datetime import datetime
from decimal import Decimal

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Criar tabelas no banco de dados
with app.app_context():
    db.create_all()

# Rota principal
@app.route('/')
def index():
    return render_template('index.html')

# ==================== ROTAS REGIÃO ====================
@app.route('/regioes')
def listar_regioes():
    regioes = Regiao.query.all()
    return render_template('regiao/listar.html', regioes=regioes)

@app.route('/regioes/nova', methods=['GET', 'POST'])
def nova_regiao():
    if request.method == 'POST':
        nome_regiao = request.form['nome_regiao']
        regiao = Regiao(nome_regiao=nome_regiao)
        db.session.add(regiao)
        db.session.commit()
        flash('Região cadastrada com sucesso!', 'success')
        return redirect(url_for('listar_regioes'))
    return render_template('regiao/form.html')

@app.route('/regioes/editar/<int:id>', methods=['GET', 'POST'])
def editar_regiao(id):
    regiao = Regiao.query.get_or_404(id)
    if request.method == 'POST':
        regiao.nome_regiao = request.form['nome_regiao']
        db.session.commit()
        flash('Região atualizada com sucesso!', 'success')
        return redirect(url_for('listar_regioes'))
    return render_template('regiao/form.html', regiao=regiao)

@app.route('/regioes/deletar/<int:id>')
def deletar_regiao(id):
    regiao = Regiao.query.get_or_404(id)
    db.session.delete(regiao)
    db.session.commit()
    flash('Região deletada com sucesso!', 'success')
    return redirect(url_for('listar_regioes'))

# ==================== ROTAS VENDEDOR ====================
@app.route('/vendedores')
def listar_vendedores():
    vendedores = Vendedor.query.all()
    return render_template('vendedor/listar.html', vendedores=vendedores)

@app.route('/vendedores/novo', methods=['GET', 'POST'])
def novo_vendedor():
    if request.method == 'POST':
        vendedor = Vendedor(
            nome_vendedor=request.form['nome_vendedor'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            id_regiao=request.form['id_regiao']
        )
        db.session.add(vendedor)
        db.session.commit()
        flash('Vendedor cadastrado com sucesso!', 'success')
        return redirect(url_for('listar_vendedores'))
    regioes = Regiao.query.all()
    return render_template('vendedor/form.html', regioes=regioes)

@app.route('/vendedores/editar/<int:id>', methods=['GET', 'POST'])
def editar_vendedor(id):
    vendedor = Vendedor.query.get_or_404(id)
    if request.method == 'POST':
        vendedor.nome_vendedor = request.form['nome_vendedor']
        vendedor.email = request.form['email']
        vendedor.telefone = request.form['telefone']
        vendedor.id_regiao = request.form['id_regiao']
        db.session.commit()
        flash('Vendedor atualizado com sucesso!', 'success')
        return redirect(url_for('listar_vendedores'))
    regioes = Regiao.query.all()
    return render_template('vendedor/form.html', vendedor=vendedor, regioes=regioes)

@app.route('/vendedores/deletar/<int:id>')
def deletar_vendedor(id):
    vendedor = Vendedor.query.get_or_404(id)
    db.session.delete(vendedor)
    db.session.commit()
    flash('Vendedor deletado com sucesso!', 'success')
    return redirect(url_for('listar_vendedores'))

# ==================== ROTAS CLIENTE ====================
@app.route('/clientes')
def listar_clientes():
    clientes = Cliente.query.all()
    return render_template('cliente/listar.html', clientes=clientes)

@app.route('/clientes/novo', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        cliente = Cliente(
            nome_cliente=request.form['nome_cliente'],
            cnpj=request.form['cnpj'],
            endereco=request.form['endereco'],
            cidade=request.form['cidade'],
            estado=request.form['estado'],
            id_vendedor=request.form['id_vendedor']
        )
        db.session.add(cliente)
        db.session.commit()
        flash('Cliente cadastrado com sucesso!', 'success')
        return redirect(url_for('listar_clientes'))
    vendedores = Vendedor.query.all()
    return render_template('cliente/form.html', vendedores=vendedores)

@app.route('/clientes/editar/<int:id>', methods=['GET', 'POST'])
def editar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        cliente.nome_cliente = request.form['nome_cliente']
        cliente.cnpj = request.form['cnpj']
        cliente.endereco = request.form['endereco']
        cliente.cidade = request.form['cidade']
        cliente.estado = request.form['estado']
        cliente.id_vendedor = request.form['id_vendedor']
        db.session.commit()
        flash('Cliente atualizado com sucesso!', 'success')
        return redirect(url_for('listar_clientes'))
    vendedores = Vendedor.query.all()
    return render_template('cliente/form.html', cliente=cliente, vendedores=vendedores)

@app.route('/clientes/deletar/<int:id>')
def deletar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente deletado com sucesso!', 'success')
    return redirect(url_for('listar_clientes'))

# ==================== ROTAS MEDICAMENTO ====================
@app.route('/medicamentos')
def listar_medicamentos():
    medicamentos = Medicamento.query.all()
    return render_template('medicamento/listar.html', medicamentos=medicamentos)

@app.route('/medicamentos/novo', methods=['GET', 'POST'])
def novo_medicamento():
    if request.method == 'POST':
        medicamento = Medicamento(
            nome_comercial=request.form['nome_comercial'],
            principio_ativo=request.form['principio_ativo'],
            dosagem=request.form['dosagem'],
            preco_custo=Decimal(request.form['preco_custo']),
            preco_venda=Decimal(request.form['preco_venda']),
            estoque=int(request.form['estoque'])
        )
        db.session.add(medicamento)
        db.session.commit()
        flash('Medicamento cadastrado com sucesso!', 'success')
        return redirect(url_for('listar_medicamentos'))
    return render_template('medicamento/form.html')

@app.route('/medicamentos/editar/<int:id>', methods=['GET', 'POST'])
def editar_medicamento(id):
    medicamento = Medicamento.query.get_or_404(id)
    if request.method == 'POST':
        medicamento.nome_comercial = request.form['nome_comercial']
        medicamento.principio_ativo = request.form['principio_ativo']
        medicamento.dosagem = request.form['dosagem']
        medicamento.preco_custo = Decimal(request.form['preco_custo'])
        medicamento.preco_venda = Decimal(request.form['preco_venda'])
        medicamento.estoque = int(request.form['estoque'])
        db.session.commit()
        flash('Medicamento atualizado com sucesso!', 'success')
        return redirect(url_for('listar_medicamentos'))
    return render_template('medicamento/form.html', medicamento=medicamento)

@app.route('/medicamentos/deletar/<int:id>')
def deletar_medicamento(id):
    medicamento = Medicamento.query.get_or_404(id)
    db.session.delete(medicamento)
    db.session.commit()
    flash('Medicamento deletado com sucesso!', 'success')
    return redirect(url_for('listar_medicamentos'))

# ==================== ROTAS MÉDICO ====================
@app.route('/medicos')
def listar_medicos():
    medicos = Medico.query.all()
    return render_template('medico/listar.html', medicos=medicos)

@app.route('/medicos/novo', methods=['GET', 'POST'])
def novo_medico():
    if request.method == 'POST':
        medico = Medico(
            nome_medico=request.form['nome_medico'],
            crm=request.form['crm'],
            especialidade=request.form['especialidade'],
            telefone=request.form['telefone']
        )
        db.session.add(medico)
        db.session.commit()
        flash('Médico cadastrado com sucesso!', 'success')
        return redirect(url_for('listar_medicos'))
    return render_template('medico/form.html')

@app.route('/medicos/editar/<int:id>', methods=['GET', 'POST'])
def editar_medico(id):
    medico = Medico.query.get_or_404(id)
    if request.method == 'POST':
        medico.nome_medico = request.form['nome_medico']
        medico.crm = request.form['crm']
        medico.especialidade = request.form['especialidade']
        medico.telefone = request.form['telefone']
        db.session.commit()
        flash('Médico atualizado com sucesso!', 'success')
        return redirect(url_for('listar_medicos'))
    return render_template('medico/form.html', medico=medico)

@app.route('/medicos/deletar/<int:id>')
def deletar_medico(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    flash('Médico deletado com sucesso!', 'success')
    return redirect(url_for('listar_medicos'))

# ==================== ROTAS PRESCRIÇÃO ====================
@app.route('/prescricoes')
def listar_prescricoes():
    prescricoes = Prescricao.query.all()
    return render_template('prescricao/listar.html', prescricoes=prescricoes)

@app.route('/prescricoes/nova', methods=['GET', 'POST'])
def nova_prescricao():
    if request.method == 'POST':
        prescricao = Prescricao(
            id_medico=request.form['id_medico'],
            id_medicamento=request.form['id_medicamento'],
            data_registro=datetime.strptime(request.form['data_registro'], '%Y-%m-%d').date()
        )
        db.session.add(prescricao)
        db.session.commit()
        flash('Prescrição cadastrada com sucesso!', 'success')
        return redirect(url_for('listar_prescricoes'))
    medicos = Medico.query.all()
    medicamentos = Medicamento.query.all()
    return render_template('prescricao/form.html', medicos=medicos, medicamentos=medicamentos)

@app.route('/prescricoes/deletar/<int:id>')
def deletar_prescricao(id):
    prescricao = Prescricao.query.get_or_404(id)
    db.session.delete(prescricao)
    db.session.commit()
    flash('Prescrição deletada com sucesso!', 'success')
    return redirect(url_for('listar_prescricoes'))

# ==================== ROTAS VENDA ====================
@app.route('/vendas')
def listar_vendas():
    vendas = Venda.query.all()
    return render_template('venda/listar.html', vendas=vendas)

@app.route('/vendas/nova', methods=['GET', 'POST'])
def nova_venda():
    if request.method == 'POST':
        venda = Venda(
            data_venda=datetime.strptime(request.form['data_venda'], '%Y-%m-%d').date(),
            id_cliente=request.form['id_cliente'],
            id_vendedor=request.form['id_vendedor'],
            valor_total=0
        )
        db.session.add(venda)
        db.session.flush()
        
        # Processar itens da venda
        medicamento_ids = request.form.getlist('medicamento_id[]')
        quantidades = request.form.getlist('quantidade[]')
        
        valor_total = Decimal('0')
        
        for i in range(len(medicamento_ids)):
            if medicamento_ids[i] and quantidades[i]:
                medicamento = Medicamento.query.get(int(medicamento_ids[i]))
                quantidade = int(quantidades[i])
                preco_unitario = medicamento.preco_venda
                subtotal = preco_unitario * quantidade
                
                item = ItemVenda(
                    id_venda=venda.id_venda,
                    id_medicamento=medicamento.id_medicamento,
                    quantidade=quantidade,
                    preco_unitario=preco_unitario,
                    subtotal=subtotal
                )
                db.session.add(item)
                valor_total += subtotal
                
                # Atualizar estoque
                medicamento.estoque -= quantidade
        
        venda.valor_total = valor_total
        db.session.commit()
        flash('Venda cadastrada com sucesso!', 'success')
        return redirect(url_for('listar_vendas'))
    
    clientes = Cliente.query.all()
    vendedores = Vendedor.query.all()
    medicamentos = Medicamento.query.all()
    return render_template('venda/form.html', clientes=clientes, vendedores=vendedores, medicamentos=medicamentos)

@app.route('/vendas/ver/<int:id>')
def ver_venda(id):
    venda = Venda.query.get_or_404(id)
    return render_template('venda/ver.html', venda=venda)

@app.route('/vendas/deletar/<int:id>')
def deletar_venda(id):
    venda = Venda.query.get_or_404(id)
    
    # Restaurar estoque dos medicamentos
    for item in venda.itens:
        medicamento = Medicamento.query.get(item.id_medicamento)
        medicamento.estoque += item.quantidade
    
    db.session.delete(venda)
    db.session.commit()
    flash('Venda deletada com sucesso!', 'success')
    return redirect(url_for('listar_vendas'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

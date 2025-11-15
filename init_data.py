"""
Script para popular o banco de dados com dados de exemplo
Execute: python3.11 init_data.py
"""

from app import app, db
from models import Regiao, Vendedor, Cliente, Medicamento, Medico, Venda, ItemVenda, Prescricao
from datetime import datetime, date
from decimal import Decimal

def init_database():
    with app.app_context():
        # Limpar dados existentes
        print("Limpando banco de dados...")
        db.drop_all()
        db.create_all()
        
        # Criar Regiões
        print("Criando regiões...")
        regiao_sul = Regiao(nome_regiao="Sul")
        regiao_sudeste = Regiao(nome_regiao="Sudeste")
        regiao_nordeste = Regiao(nome_regiao="Nordeste")
        
        db.session.add_all([regiao_sul, regiao_sudeste, regiao_nordeste])
        db.session.commit()
        
        # Criar Vendedores
        print("Criando vendedores...")
        vendedor1 = Vendedor(
            nome_vendedor="João Silva",
            email="joao.silva@farmacia.com",
            telefone="(11) 98765-4321",
            id_regiao=regiao_sudeste.id_regiao
        )
        vendedor2 = Vendedor(
            nome_vendedor="Maria Santos",
            email="maria.santos@farmacia.com",
            telefone="(21) 97654-3210",
            id_regiao=regiao_sudeste.id_regiao
        )
        vendedor3 = Vendedor(
            nome_vendedor="Carlos Oliveira",
            email="carlos.oliveira@farmacia.com",
            telefone="(51) 96543-2109",
            id_regiao=regiao_sul.id_regiao
        )
        
        db.session.add_all([vendedor1, vendedor2, vendedor3])
        db.session.commit()
        
        # Criar Clientes
        print("Criando clientes...")
        cliente1 = Cliente(
            nome_cliente="Farmácia Saúde Total",
            cnpj="12.345.678/0001-90",
            endereco="Rua das Flores, 123",
            cidade="São Paulo",
            estado="SP",
            id_vendedor=vendedor1.id_vendedor
        )
        cliente2 = Cliente(
            nome_cliente="Drogaria Bem Estar",
            cnpj="98.765.432/0001-10",
            endereco="Av. Principal, 456",
            cidade="Rio de Janeiro",
            estado="RJ",
            id_vendedor=vendedor2.id_vendedor
        )
        cliente3 = Cliente(
            nome_cliente="Farmácia Popular",
            cnpj="11.222.333/0001-44",
            endereco="Rua Central, 789",
            cidade="Porto Alegre",
            estado="RS",
            id_vendedor=vendedor3.id_vendedor
        )
        
        db.session.add_all([cliente1, cliente2, cliente3])
        db.session.commit()
        
        # Criar Medicamentos
        print("Criando medicamentos...")
        medicamentos = [
            Medicamento(
                nome_comercial="Dipirona 500mg",
                principio_ativo="Dipirona Sódica",
                dosagem="500mg",
                preco_custo=Decimal("5.50"),
                preco_venda=Decimal("12.90"),
                estoque=150
            ),
            Medicamento(
                nome_comercial="Paracetamol 750mg",
                principio_ativo="Paracetamol",
                dosagem="750mg",
                preco_custo=Decimal("4.20"),
                preco_venda=Decimal("9.90"),
                estoque=200
            ),
            Medicamento(
                nome_comercial="Amoxicilina 500mg",
                principio_ativo="Amoxicilina",
                dosagem="500mg",
                preco_custo=Decimal("15.00"),
                preco_venda=Decimal("35.00"),
                estoque=80
            ),
            Medicamento(
                nome_comercial="Ibuprofeno 600mg",
                principio_ativo="Ibuprofeno",
                dosagem="600mg",
                preco_custo=Decimal("8.50"),
                preco_venda=Decimal("18.90"),
                estoque=120
            ),
            Medicamento(
                nome_comercial="Omeprazol 20mg",
                principio_ativo="Omeprazol",
                dosagem="20mg",
                preco_custo=Decimal("12.00"),
                preco_venda=Decimal("28.50"),
                estoque=100
            )
        ]
        
        db.session.add_all(medicamentos)
        db.session.commit()
        
        # Criar Médicos
        print("Criando médicos...")
        medico1 = Medico(
            nome_medico="Dr. Pedro Almeida",
            crm="12345-SP",
            especialidade="Clínico Geral",
            telefone="(11) 3456-7890"
        )
        medico2 = Medico(
            nome_medico="Dra. Ana Costa",
            crm="67890-RJ",
            especialidade="Pediatra",
            telefone="(21) 2345-6789"
        )
        medico3 = Medico(
            nome_medico="Dr. Roberto Lima",
            crm="54321-RS",
            especialidade="Cardiologista",
            telefone="(51) 3210-9876"
        )
        
        db.session.add_all([medico1, medico2, medico3])
        db.session.commit()
        
        # Criar Prescrições
        print("Criando prescrições...")
        prescricao1 = Prescricao(
            id_medico=medico1.id_medico,
            id_medicamento=medicamentos[0].id_medicamento,
            data_registro=date(2024, 11, 1)
        )
        prescricao2 = Prescricao(
            id_medico=medico2.id_medico,
            id_medicamento=medicamentos[1].id_medicamento,
            data_registro=date(2024, 11, 5)
        )
        prescricao3 = Prescricao(
            id_medico=medico3.id_medico,
            id_medicamento=medicamentos[4].id_medicamento,
            data_registro=date(2024, 11, 10)
        )
        
        db.session.add_all([prescricao1, prescricao2, prescricao3])
        db.session.commit()
        
        # Criar Vendas
        print("Criando vendas...")
        
        # Venda 1
        venda1 = Venda(
            data_venda=date(2024, 11, 15),
            id_cliente=cliente1.id_cliente,
            id_vendedor=vendedor1.id_vendedor,
            valor_total=Decimal("0")
        )
        db.session.add(venda1)
        db.session.flush()
        
        item1_venda1 = ItemVenda(
            id_venda=venda1.id_venda,
            id_medicamento=medicamentos[0].id_medicamento,
            quantidade=10,
            preco_unitario=medicamentos[0].preco_venda,
            subtotal=medicamentos[0].preco_venda * 10
        )
        item2_venda1 = ItemVenda(
            id_venda=venda1.id_venda,
            id_medicamento=medicamentos[2].id_medicamento,
            quantidade=5,
            preco_unitario=medicamentos[2].preco_venda,
            subtotal=medicamentos[2].preco_venda * 5
        )
        
        db.session.add_all([item1_venda1, item2_venda1])
        venda1.valor_total = item1_venda1.subtotal + item2_venda1.subtotal
        medicamentos[0].estoque -= 10
        medicamentos[2].estoque -= 5
        
        # Venda 2
        venda2 = Venda(
            data_venda=date(2024, 11, 14),
            id_cliente=cliente2.id_cliente,
            id_vendedor=vendedor2.id_vendedor,
            valor_total=Decimal("0")
        )
        db.session.add(venda2)
        db.session.flush()
        
        item1_venda2 = ItemVenda(
            id_venda=venda2.id_venda,
            id_medicamento=medicamentos[1].id_medicamento,
            quantidade=15,
            preco_unitario=medicamentos[1].preco_venda,
            subtotal=medicamentos[1].preco_venda * 15
        )
        item2_venda2 = ItemVenda(
            id_venda=venda2.id_venda,
            id_medicamento=medicamentos[3].id_medicamento,
            quantidade=8,
            preco_unitario=medicamentos[3].preco_venda,
            subtotal=medicamentos[3].preco_venda * 8
        )
        
        db.session.add_all([item1_venda2, item2_venda2])
        venda2.valor_total = item1_venda2.subtotal + item2_venda2.subtotal
        medicamentos[1].estoque -= 15
        medicamentos[3].estoque -= 8
        
        db.session.commit()
        
        print("\n✓ Banco de dados inicializado com sucesso!")
        print("\nDados criados:")
        print(f"  - {len([regiao_sul, regiao_sudeste, regiao_nordeste])} regiões")
        print(f"  - {len([vendedor1, vendedor2, vendedor3])} vendedores")
        print(f"  - {len([cliente1, cliente2, cliente3])} clientes")
        print(f"  - {len(medicamentos)} medicamentos")
        print(f"  - {len([medico1, medico2, medico3])} médicos")
        print(f"  - {len([prescricao1, prescricao2, prescricao3])} prescrições")
        print(f"  - 2 vendas com múltiplos itens")
        print("\nAcesse http://localhost:5000 para visualizar o sistema!")

if __name__ == "__main__":
    init_database()

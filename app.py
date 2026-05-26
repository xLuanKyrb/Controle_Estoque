from flask import Flask, render_template, request, jsonify, session, abort
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from functools import wraps

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cme_upa_santapaula_ultimate.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ==========================================
# 1. TABELA
# ==========================================

class ItemCatalogo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    categoria = db.Column(db.String(50), nullable=False)
    limite_lavagens = db.Column(db.Integer, default=50)
    metodo_padrao = db.Column(db.String(50), default='AUTOCLAVE')

    
# ==========================================
# 2. ROTAS
# ==========================================

@app.route('/')
def index():
    itens = ItemCatalogo.query.order_by(ItemCatalogo.nome).all()
    return render_template('index.html', itens=itens)

@app.route('/api/cadastrar_item', methods=['POST'])
def cadastrar_item():
    dados = request.get_json()

    existe = ItemCatalogo.query.filter_by(nome=dados['nome']).first()
    if existe:
        return jsonify({'error': 'Item já existe'}), 400
    
    novo_item = ItemCatalogo(
        nome=dados['nome'],
        categoria=dados['categoria'],
        limite_lavagens=int(dados['limite_lavagens']),
        metodo_padrao=dados['metodo_padrao']
    )

    db.session.add(novo_item)
    db.session.commit()

    return jsonify({'message': 'Item cadastrado com sucesso'})

@app.route('/api/excluir_item/<int:item_id>', methods=['DELETE'])
def excluir_item(id):
    item = ItemCatalago.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Item excluído com sucesso'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
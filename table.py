from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///banco.db"

db = SQLAlchemy(app)


class Empresa(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    nome_empresa= db.Column(db.String(100), nullable = False)
    funcionario = db.Column(db.String(100), nullable = False)
    salario = db.Column(db.String(100), nullable = False)
    email = db.Column(db.String(100), unique = True, nullable = False)
    sector= db.Column(db.String(100),nullable = False)

#CRIAR dados 

@app.route('/empresa', methods=['POST'])

def criar_empresa():
    dados = request.get_json()
    for item in dados:
        nova_empresa = Empresa(nome_empresa=item['nome_empresa'], 
                           funcionario=item['funcionario'], 
                           salario =item['salario'], 
                           email=item['email'],
                           sector = item['sector']
)
    db.session.add(nova_empresa)
    db.session.commit()
    
    return jsonify({
        "mensagem": "Dados Inseridos com sucessos", 
        
        "empresa":{
                    
                "id":nova_empresa.id,
                "nome_empresa":nova_empresa.nome_empresa,
                "funcionario":nova_empresa.funcionario,
                "salario":nova_empresa.salario,
                "email":nova_empresa.email,
                "sector":nova_empresa.sector
                       
            }
        }
)
    
@app.route('/empresa', methods = ['GET'])
def get_empresa():
    empresas=Empresa.query.all()
    listar_empresa = [
        {
            "id":empresa.id, 
            "nome_empresa":empresa.nome_empresa, 
            'funcionario':empresa.funcionario,
            "salario":empresa.salario,
            "email":empresa.email,
            "sector":empresa.sector
        }
        for empresa in empresas
    ]
    return jsonify(listar_empresa)

@app.route('/empresa/<int:id>', methods = ['GET'])
def get_empresa_by_id(id):
    empresa = Empresa.query.get(id)
    if empresa is None:
        abort(404)
        
    return jsonify(
        
        {
            "id":empresa.id, 
            "nome_empresa":empresa.nome_empresa, 
            'funcionario':empresa.funcionario,
            "salario":empresa.salario,
            "email":empresa.email,
            "sector":empresa.sector
        }
    )


#Atualizar pelo id

@app.route('/empresa/<int:id>', methods=['PUT'])
def atualizar_tabela(id):
    
    empresa = db.session.get(Empresa, id)

    if empresa is None:
        return jsonify ({"ERRO": "Empresa não encontrada"}), 404
    
    dados=request.get_json()
        
    empresa.nome_empresa = dados.get("nome_empresa",empresa.nome_empresa)
    empresa.funcionario= dados.get('funcionario',empresa.funcionario)
    empresa.salario = dados.get("salario", empresa.salario)
    empresa.email = dados.get("email",empresa.email)
    empresa.sector = dados.get("sector", empresa.sector)
    
    db.session.commit()
    
    return jsonify ({"mensagem":"Tabela atualizada com sucesso",
             "empresa":{
                 "id":empresa.id,
                 "nome_empresa":empresa.nome_empresa,
                 "funcionario":empresa.funcionario,
                 "salario":empresa.salario,
                 "email":empresa.email,
                 "sector":empresa.sector
             }
            
            
            }), 200

 
    
@app.route('/empresa/<int:id>', methods=['DELETE'])
def deletar_id(id):
    empresa=Empresa.query.get(id)
    if empresa is None:
        abort(404)
    db.session.delete(empresa)
    db.session.commit()
    
    

    


if __name__ == '__main__':
    
    with app.app_context():
        db.create_all()

app.run(debug= True)
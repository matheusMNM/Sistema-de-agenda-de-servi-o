from flask import Flask,request,send_file
import json
import sqlite3
app = Flask(__name__)

@app.route('/CONFIG')
def page_config():
    return send_file('config.html')
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/ADCIONAR_SERVIÇO',methods=['POST'])
def adc_serviço():
    nome=request.form['nome_do_serviço']
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO "serviços" ("Nome_do_serviço")
        VALUES (?)
    ''', (nome,))
    conexao.commit()
    conexao.close()
    return'ok!'
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/LISTAR_SERVIÇOS',methods=['GET'])
def lista_de_servico():
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('SELECT *FROM "serviços"')
    dados = cursor.fetchall()
    conexao.close()
    return json.dumps({"dados":dados})
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/EXCLUIR_SERVIÇO',methods=['POST'])
def excluir_serviço():
    id=request.form['servico']
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM "serviços" WHERE Nome_do_serviço=?',(id,))
    conexao.commit()
    conexao.close()
    print(id)
    return'ok!'
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/CADASTRO_DIA_DE_SERVICO',methods=['POST'])
def cadastro_dia_de_serviço():
    serviço=request.form['serviço']
    dia_de_serviço=request.form['dia_de_serviço']
    horario=request.form['horario']
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO "dias_de_serviço" ("serviço","Data","horario")
        VALUES (?,?,?)
    ''', (serviço,dia_de_serviço,horario))
    conexao.commit()
    conexao.close()
    return "ok!"
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/Agenda')
def page_agenda():
    return send_file('Agendar.html')
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/dias_disponiveis',methods=['GET'])
def dias_disponiveis():
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('SELECT *FROM "dias_de_serviço"')
    dados = cursor.fetchall()
    conexao.close()
    return json.dumps({"dados":dados})
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/Agendar',methods=['post'])
def agendar():
    nome=request.form['nome']
    data=request.form['data']
    email=request.form['email']
    telefone=request.form['telefone']
    servico=request.form['servi']
    dia_do_agendamento=request.form['data_do_agandamento']
    horario_do_agendamento=request.form['horario_do_agendamento']
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO "Agendas" ("Nome","data de nascimento","Email","Telefone","Data","servico_solicitado","horario")
        VALUES (?,?,?,?,?,?,?)
    ''', (nome,data,email,str(telefone),dia_do_agendamento,servico,horario_do_agendamento))
    conexao.commit()
    conexao.close()

    return "ok!"
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/consultar_agendamento',methods=['GET'])
def consultar_agendamento():
    conexao = sqlite3.connect("BANCO DE DADOS.db")
    cursor = conexao.cursor()
    cursor.execute('SELECT *FROM "Agendas"')
    dados = cursor.fetchall()
    conexao.close()
    return json.dumps({"dados":dados})
#/////////////////////////////////////////////////////////////////////////////////////////////
@app.route('/')
def page_home():
    return send_file('index.html')

if __name__ == "__main__":
    app.run(debug=True)
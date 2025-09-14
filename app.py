from flask import Flask, render_template

app = Flask(__name__)

# Dados do cardápio (pode ser substituído por banco de dados depois)
cardapio_semanal = {
    'segunda': ['Feijão', 'Arroz Integral', 'Frango Grelhado', 'Salada Verde', 'Sobremesa: Fruta'],
    'terca': ['Feijão', 'Arroz', 'Carne Assada', 'Legumes Refogados', 'Sobremesa: Pudim'],
    'quarta': ['Feijão', 'Arroz', 'Peixe Assado', 'Vegetais no Vapor', 'Sobremesa: Gelatina'],
    'quinta': ['Feijão', 'Arroz', 'Ovos Cozidos', 'Salada de Grãos', 'Sobremesa: Iogurte'],
    'sexta': ['Feijão', 'Arroz', 'Lasanha Vegetariana', 'Salada Caprese', 'Sobremesa: Brownie']
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    return render_template('menu.html', cardapio=cardapio_semanal)

@app.route('/horarios')
def horarios():
    return render_template('horarios.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
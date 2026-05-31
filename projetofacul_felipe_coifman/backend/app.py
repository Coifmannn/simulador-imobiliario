import os
from flask import Flask, render_template, request
from modelos import Apartamento, Casa, Estudio
from exportador import ExportadorOrcamento

# Configura o Flask para buscar o HTML e CSS na pasta externa do frontend.
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, 
            template_folder=os.path.join(diretorio_atual, '..', 'frontend', 'templates'),
            static_folder=os.path.join(diretorio_atual, '..', 'frontend', 'static'))

def construir_imovel(tipo, quartos, vagas, garagem, criancas):
    if tipo == "1":
        return Apartamento(int(quartos), garagem == 'S', criancas == 'S')
    elif tipo == "2":
        return Casa(int(quartos), garagem == 'S')
    elif tipo == "3":
        return Estudio(int(vagas))
    return None

@app.route('/')
def index():
    return render_template('index.html', resultado=None)

@app.route('/calcular', methods=['POST'])
def calcular():
    tipo = request.form.get('tipo')
    quartos = int(request.form.get('quartos', 1))
    vagas = int(request.form.get('vagas', 0))
    garagem = request.form.get('garagem', 'N')
    criancas = request.form.get('criancas', 'N')
    parcelas = int(request.form.get('parcelas', 5))

    imovel = construir_imovel(tipo, quartos, vagas, garagem, criancas)
    aluguel_mensal = imovel.calcular_aluguel_mensal()
    parc_contrato_valor = imovel.taxa_contrato_total / parcelas

    resultado = {
        "aluguel": aluguel_mensal,
        "parcela_contrato": parc_contrato_valor,
        "total_inicial": aluguel_mensal + parc_contrato_valor
    }

    tabela = []
    for i in range(1, 13):
        p_contrato = parc_contrato_valor if i <= parcelas else 0.00
        tabela.append({
            "parcela": f"Mês {i:02d}",
            "tipo": imovel.tipo,
            "aluguel": f"R$ {aluguel_mensal:.2f}",
            "contrato": f"R$ {p_contrato:.2f}",
            "total": f"R$ {(aluguel_mensal + p_contrato):.2f}"
        })

    return render_template('index.html', tipo=tipo, quartos=quartos, vagas=vagas,
                           garagem=(garagem == 'S'), criancas=(criancas == 'S'),
                           parcelas=parcelas, resultado=resultado, tabela=tabela)

@app.route('/exportar', methods=['POST'])
def exportar():
    tipo = request.form.get('tipo_imovel')
    quartos = request.form.get('quartos')
    vagas = request.form.get('vagas')
    garagem = request.form.get('garagem')
    criancas = request.form.get('criancas')
    parcelas = int(request.form.get('parcelas'))

    imovel = construir_imovel(tipo, quartos, vagas, garagem, criancas)

    ExportadorOrcamento.gerar_csv("../orcamento_web.csv", imovel, parcelas)

    aluguel_mensal = imovel.calcular_aluguel_mensal()
    parc_contrato_valor = imovel.taxa_contrato_total / parcelas
    resultado = {"aluguel": aluguel_mensal, "parcela_contrato": parc_contrato_valor,
                 "total_inicial": aluguel_mensal + parc_contrato_valor}

    tabela = []
    for i in range(1, 13):
        p_contrato = parc_contrato_valor if i <= parcelas else 0.00
        tabela.append({"parcela": f"Mês {i:02d}", "tipo": imovel.tipo, "aluguel": f"R$ {aluguel_mensal:.2f}",
                      "contrato": f"R$ {p_contrato:.2f}", "total": f"R$ {(aluguel_mensal + p_contrato):.2f}"})

    return render_template('index.html', tipo=tipo, quartos=int(quartos), vagas=int(vagas),
                           garagem=(garagem == 'S'), criancas=(criancas == 'S'),
                           parcelas=parcelas, resultado=resultado, tabela=tabela,
                           msg_sucesso="Arquivo 'orcamento_web.csv' gerado com sucesso!")

if __name__ == '__main__':
    app.run(debug=True)

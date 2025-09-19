from flask import Flask, render_template, request

app= Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            total_entrada= float(request.form.get("entrada", 0))

            #gastos por categoria
            gastos = {
                "casa": float(request.form.get("casa", 0)),
                "transporte": float(request.form.get("transporte", 0)),
                "alimentação": float(request.form.get("alimentação", 0)),
                "lazer": float(request.form.get("lazer", 0)),
                "saúde": float(request.form.get("saude", 0)),
                "educação": float(request.form.get("educação", 0)),
                "outros": float(request.form.get("outros", 0))
            }
            
            total_saida= sum(gastos.values())
            restante= total_entrada - total_saida

            return render_template(
                'index.html',
                total_entrada= f"{total_entrada :.2f}",
                total_saida= f"{total_saida :.2f}",
                restante= f"{restante :.2f}",
                gastos=gastos
            )
        
        except ValueError:
            return render_template('index.html', error="Digite apenas numeros validos.")
    
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)
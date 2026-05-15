from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def curriculo():
    # Dados do currículo
    nome = "João Garcia"
    endereco = "Rua Maria Rezende do prado, 107 - Contagem, MG"
    ocupacao = "Desenvolvedor Web e Mobile"
    educacao = "Estudante de programação - (Concluir em 2026)"

    # Estrutura HTML com estilização CSS moderna incorporada
    html_template = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Currículo - {nome}</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f4f7f6;
                color: #333;
                margin: 0;
                padding: 40px 20px;
                display: flex;
                justify-content: center;
            }}
            .container {{
                background: #ffffff;
                max-width: 600px;
                width: 100%;
                padding: 30px;
                border-radius: 8px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #2c3e50;
                margin-top: 0;
                border-bottom: 2px solid #3498db;
                padding-bottom: 10px;
            }}
            .info-group {{
                margin-bottom: 20px;
            }}
            .label {{
                font-weight: bold;
                color: #7f8c8d;
                text-transform: uppercase;
                font-size: 0.85rem;
                display: block;
                margin-bottom: 5px;
            }}
            .value {{
                font-size: 1.1rem;
                color: #34495e;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Currículo Profissional</h1>
            
            <div class="info-group">
                <span class="label">Nome</span>
                <span class="value">{nome}</span>
            </div>
            
            <div class="info-group">
                <span class="label">Ocupação</span>
                <span class="value">{ocupacao}</span>
            </div>
            
            <div class="info-group">
                <span class="label">Endereço</span>
                <span class="value">{endereco}</span>
            </div>
            
            <div class="info-group">
                <span class="label">Educação</span>
                <span class="value">{educacao}</span>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_template)

if __name__ == '__main__':
    # Mantida a porta alternativa 8080 caso a porta 5000 continue bloqueada
    app.run(debug=True, port=8080)

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Docker TP</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #1e3a8a);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                color: white;
            }

            .container {
                background: white;
                color: #1e293b;
                width: 90%;
                max-width: 650px;
                padding: 45px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 20px 50px rgba(0,0,0,0.3);
            }

            .icon {
                font-size: 55px;
                margin-bottom: 20px;
            }

            h1 {
                font-size: 30px;
                margin-bottom: 15px;
                color: #1e3a8a;
            }

            p {
                color: #64748b;
                line-height: 1.7;
                margin-bottom: 25px;
            }

            .status {
                background: #dcfce7;
                color: #15803d;
                padding: 12px 20px;
                border-radius: 30px;
                display: inline-block;
                font-weight: bold;
                margin-bottom: 25px;
            }

            .info {
                background: #f1f5f9;
                padding: 18px;
                border-radius: 12px;
                margin-bottom: 25px;
            }

            .info h3 {
                color: #1e3a8a;
                margin-bottom: 8px;
            }

            button {
                background: #2563eb;
                color: white;
                border: none;
                padding: 14px 30px;
                border-radius: 10px;
                font-size: 15px;
                font-weight: bold;
                cursor: pointer;
            }

            button:hover {
                background: #1d4ed8;
            }

            footer {
                margin-top: 30px;
                color: #94a3b8;
                font-size: 13px;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <div class="icon">🐳</div>

            <h1>Welcome to Docker TP!</h1>

            <p>
                Votre application Flask est prête !
                Elle fonctionne dans un environnement
                Docker avec succès.
            </p>

            <div class="status">
                ● Application opérationnelle
            </div>

            <div class="info">
                <h3>Informations du projet</h3>
                <p>
                    Framework : Flask<br>
                    Technologie : Python<br>
                    Port : 5000<br>
                    Environnement : Docker
                </p>
            </div>

            <button onclick="alert('Votre application fonctionne correctement !')">
                Tester l'application
            </button>

            <footer>
                © 2026 - Docker & Flask | TP pratique
            </footer>

        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SwiftDrop | Canlı</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <style>
            body { background-color: #0f172a; color: white; font-family: sans-serif; }
            .rocket { font-size: 5rem; animation: float 3s ease-in-out infinite; }
            @keyframes float {
                0% { transform: translateY(0px); }
                50% { transform: translateY(-20px); }
                100% { transform: translateY(0px); }
            }
        </style>
    </head>
    <body class="flex items-center justify-center h-screen overflow-hidden">
        <div class="text-center">
            <div class="rocket mb-8">🚀</div>
            <h1 class="text-5xl font-extrabold mb-4 bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500">
                SwiftDrop Canlıda!
            </h1>
            <p class="text-gray-400 text-xl mb-8">CI/CD Pipeline ve Ansible ile tam otomasyon sağlandı.</p>
            <div class="inline-block bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-6 rounded-full transition duration-300 shadow-lg shadow-blue-500/50">
                Geliştirici: Fatmanur Asa
            </div>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
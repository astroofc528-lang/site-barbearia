from flask import Flask, render_template_string, request
from urllib.parse import quote

app = Flask(__name__)

WHATSAPP_NUMERO = "5511998293439"  # coloque seu número aqui: 55 + DDD + número

HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<title>Barbearia Prime</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, sans-serif;
}

body{
    background:#0b0b0b;
    color:white;
}

header{
    height:100vh;
    background:
    linear-gradient(rgba(0,0,0,.75), rgba(0,0,0,.85)),
    url("https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=1600&q=80");
    background-size:cover;
    background-position:center;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
    padding:20px;
}

header h1{
    font-size:55px;
    color:#d4af37;
    text-transform:uppercase;
    letter-spacing:3px;
}

header p{
    font-size:22px;
    margin:20px 0;
    max-width:700px;
}

.btn{
    background:#d4af37;
    color:#111;
    padding:15px 28px;
    border-radius:40px;
    text-decoration:none;
    font-weight:bold;
    transition:.3s;
    display:inline-block;
    border:none;
    cursor:pointer;
}

.btn:hover{
    transform:scale(1.08);
    background:white;
}

nav{
    position:fixed;
    top:0;
    width:100%;
    background:rgba(0,0,0,.85);
    padding:15px;
    z-index:10;
    text-align:center;
}

nav a{
    color:white;
    margin:0 15px;
    text-decoration:none;
    font-weight:bold;
}

nav a:hover{
    color:#d4af37;
}

section{
    padding:70px 8%;
}

.titulo{
    text-align:center;
    font-size:38px;
    color:#d4af37;
    margin-bottom:40px;
}

.sobre{
    display:grid;
    grid-template-columns:repeat(auto-fit, minmax(280px, 1fr));
    gap:30px;
    align-items:center;
}

.sobre img{
    width:100%;
    border-radius:20px;
    box-shadow:0 0 25px #000;
}

.card-area{
    display:grid;
    grid-template-columns:repeat(auto-fit, minmax(230px, 1fr));
    gap:25px;
}

.card{
    background:#161616;
    padding:25px;
    border-radius:18px;
    text-align:center;
    box-shadow:0 0 18px rgba(212,175,55,.15);
    transition:.3s;
}

.card:hover{
    transform:translateY(-10px) scale(1.03);
    box-shadow:0 0 30px rgba(212,175,55,.35);
}

.card h3{
    color:#d4af37;
    margin-bottom:10px;
}

.preco{
    font-size:25px;
    font-weight:bold;
    color:white;
    margin-top:15px;
}

table{
    width:100%;
    border-collapse:collapse;
    background:#151515;
    border-radius:15px;
    overflow:hidden;
}

th, td{
    padding:18px;
    text-align:center;
    border-bottom:1px solid #333;
}

th{
    background:#d4af37;
    color:#111;
}

.formulario{
    max-width:600px;
    margin:auto;
    background:#151515;
    padding:30px;
    border-radius:20px;
    box-shadow:0 0 25px rgba(212,175,55,.2);
}

input, select, textarea{
    width:100%;
    padding:14px;
    margin-bottom:15px;
    border:none;
    border-radius:10px;
    outline:none;
    font-size:16px;
}

button{
    width:100%;
    font-size:17px;
}

footer{
    background:#050505;
    text-align:center;
    padding:30px;
    color:#aaa;
}

.zap-fixo{
    position:fixed;
    right:20px;
    bottom:20px;
    background:#25D366;
    color:white;
    padding:18px 22px;
    border-radius:50px;
    text-decoration:none;
    font-weight:bold;
    box-shadow:0 0 20px #25D366;
    z-index:20;
}

@media(max-width:700px){
    header h1{
        font-size:36px;
    }

    nav a{
        display:inline-block;
        margin:6px;
        font-size:14px;
    }
}
</style>
</head>

<body>

<nav>
    <a href="#inicio">Início</a>
    <a href="#sobre">Sobre</a>
    <a href="#servicos">Serviços</a>
    <a href="#tabela">Tabela</a>
    <a href="#agendamento">Agendar</a>
</nav>

<header id="inicio">
    <h1>Barbearia Prime</h1>
    <p>Cortes modernos, barba alinhada e atendimento de respeito para você sair no estilo.</p>
    <a href="#agendamento" class="btn">Agendar agora</a>
</header>

<section id="sobre">
    <h2 class="titulo">Sobre a Barbearia</h2>
    <div class="sobre">
        <div>
            <h2>Estilo, confiança e qualidade</h2>
            <p>
                A Barbearia Prime foi criada para homens que querem cuidar da aparência
                com praticidade, conforto e profissionalismo.
            </p>
            <br>
            <p>
                Trabalhamos com cortes modernos, degradê, barba, sobrancelha e combos especiais.
            </p>
        </div>

        <img src="https://images.unsplash.com/photo-1599351431202-1e0f0137899a?auto=format&fit=crop&w=1000&q=80">
    </div>
</section>

<section id="servicos">
    <h2 class="titulo">Nossos Serviços</h2>

    <div class="card-area">
        <div class="card">
            <h3>Corte Masculino</h3>
            <p>Na tesoura, máquina ou degradê.</p>
            <div class="preco">R$ 35</div>
        </div>

        <div class="card">
            <h3>Barba Completa</h3>
            <p>Alinhamento, navalha e acabamento.</p>
            <div class="preco">R$ 25</div>
        </div>

        <div class="card">
            <h3>Corte + Barba</h3>
            <p>Combo completo para renovar o visual.</p>
            <div class="preco">R$ 55</div>
        </div>

        <div class="card">
            <h3>Sobrancelha</h3>
            <p>Limpeza e alinhamento profissional.</p>
            <div class="preco">R$ 15</div>
        </div>
    </div>
</section>

<section id="tabela">
    <h2 class="titulo">Tabela de Cortes</h2>

    <table>
        <tr>
            <th>Serviço</th>
            <th>Duração</th>
            <th>Preço</th>
        </tr>
        <tr>
            <td>Corte Simples</td>
            <td>30 min</td>
            <td>R$ 30</td>
        </tr>
        <tr>
            <td>Degradê</td>
            <td>40 min</td>
            <td>R$ 35</td>
        </tr>
        <tr>
            <td>Barba</td>
            <td>25 min</td>
            <td>R$ 25</td>
        </tr>
        <tr>
            <td>Corte + Barba</td>
            <td>1 hora</td>
            <td>R$ 55</td>
        </tr>
        <tr>
            <td>Pezinho</td>
            <td>15 min</td>
            <td>R$ 10</td>
        </tr>
    </table>
</section>

<section id="agendamento">
    <h2 class="titulo">Agendamento pelo WhatsApp</h2>

    <form class="formulario" method="POST" action="/agendar">
        <input type="text" name="nome" placeholder="Seu nome" required>

        <select name="servico" required>
            <option value="">Escolha o serviço</option>
            <option>Corte Simples - R$ 30</option>
            <option>Degradê - R$ 35</option>
            <option>Barba - R$ 25</option>
            <option>Corte + Barba - R$ 55</option>
            <option>Sobrancelha - R$ 15</option>
        </select>

        <input type="date" name="data" required>
        <input type="time" name="hora" required>

        <textarea name="obs" placeholder="Observação opcional"></textarea>

        <button class="btn" type="submit">Enviar agendamento no WhatsApp</button>
    </form>
</section>

<footer>
    <p>Barbearia Prime © 2026 - Todos os direitos reservados</p>
    <p>Rua Principal, 123 - Centro</p>
</footer>

<a class="zap-fixo" href="https://wa.me/{{ numero }}" target="_blank">WhatsApp</a>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, numero=WHATSAPP_NUMERO)

@app.route("/agendar", methods=["POST"])
def agendar():
    nome = request.form["nome"]
    servico = request.form["servico"]
    data = request.form["data"]
    hora = request.form["hora"]
    obs = request.form["obs"]

    mensagem = f"""
Olá! Quero fazer um agendamento.

Nome: {nome}
Serviço: {servico}
Data: {data}
Hora: {hora}
Observação: {obs}
"""

    link = f"https://wa.me/{WHATSAPP_NUMERO}?text={quote(mensagem)}"
    return f"""
    <script>
        window.location.href = "{link}";
    </script>
    """

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template
from flask_sock import Sock
import json

app = Flask(__name__)
sock = Sock(app)

# Stocker TOUS les clients WebSocket connectés
clients = []

@sock.route('/ws')
def ws(ws):
    # Ajouter ce client à la liste
    clients.append(ws)
    print(f"🟢 Client connecté. Total: {len(clients)}")
    
    try:
         while True:
            msg = ws.receive()
            if msg is None:
                break

            try:
                data = json.loads(msg)
                print(f"📡 Données reçues: {data}")
                                # Rediffuser à TOUS les clients SAUF l'expéditeur
                for client in clients:
                    if client != ws:
                        try:
                            client.send(json.dumps(data))
                        except:
                            clients.remove(client)
            except Exception as e:
                print(f"Erreur: {e}")
    except Exception as e:
        print(f"🔴 Client déconnecté: {e}")
    finally:
        if ws in clients:
            clients.remove(ws)

@app.route('/')
def home():
    return render_template("index.html",)

@app.route('/latest')
def latest():
    return {"status": "ok"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000,debug=True)

    



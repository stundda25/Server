# Echo server program
import socket
import json

from server.request import Req
from server.response import Res
from server.games import coinflip
from server.games import dice
from server.games import tower
from server.games import depth

def handle_coinflip(reqq):
    payload = json.loads(reqq.body.decode("utf-8"))
    bet = payload.get("bet", 0)
    choice = payload.get("choice", "heads")
    server_seed = payload["server_seed"]
    client_seed = payload["client_seed"]
    nonce = int(payload.get("nonce", 0))
    return Res(coinflip.play(bet, choice, server_seed, client_seed, nonce))

def handle_dice(reqq):
    payload = json.loads(reqq.body.decode("utf-8"))
    bet = payload.get("bet", 0)
    choice = int(payload.get("choice", 1))
    server_seed = payload["server_seed"]
    client_seed = payload["client_seed"]
    nonce = int(payload.get("nonce", 0))
    return Res(dice.play(bet, choice, server_seed, client_seed, nonce))

def handle_tower(reqq):
    payload = json.loads(reqq.body.decode("utf-8"))
    bet = payload.get("bet", 0)
    difficulty = str(payload.get("difficulty", "medium"))
    server_seed = payload["server_seed"]
    client_seed = payload["client_seed"]
    nonce = int(payload.get("nonce", 0))
    return Res(tower.play(bet, difficulty, server_seed, client_seed, nonce))

def handle_depth(reqq):
    payload = json.loads(reqq.body.decode("utf-8"))
    bet = payload.get("bet", 0)
    mode = str(payload.get("mode", "over"))
    target = payload.get("target", 50)
    server_seed = payload["server_seed"]
    client_seed = payload["client_seed"]
    nonce = int(payload.get("nonce", 0))
    return Res(depth.play(bet, mode, target, server_seed, client_seed, nonce))

routes = {
    ("POST", "/games/coinflip"): handle_coinflip,
    ("POST", "/games/dice"): handle_dice,
    ("POST", "/games/tower"): handle_tower,
    ("POST", "/games/depth"): handle_depth,
}

HOST = '127.0.0.1'                 # Symbolic name meaning all available interfaces
PORT = 8080                          # Arbitrary non-privileged port
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1)
    while True:
        conn, addr = s.accept()
        with conn:
            print('Connected by', addr)
            data = conn.recv(1024)
            if not data:
                continue
            reqq = Req(data)
            handler = routes.get((reqq.method, reqq.uri))
            if handler:
                res = handler(reqq)
            else:
                res = Res({"error": "Not found"}, status = "404 Not Found")
            
            conn.sendall(res.to_bytes())
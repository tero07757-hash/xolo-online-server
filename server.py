from flask import Flask, request

app = Flask(__name__)

players = {}

@app.route('/update')
def update():
    player_id = request.args.get('id')
    x = request.args.get('x', type=float)
    z = request.args.get('z', type=float)

    if player_id is not None and x is not None and z is not None:
        players[player_id] = {"x": x, "z": z}

    other_x, other_z = 0.0, 0.0
    for pid, pos in players.items():
        if pid != player_id:
            other_x = pos["x"]
            other_z = pos["z"]
            break

    return f"{other_x},{other_z}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

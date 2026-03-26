from flask import Flask, render_template, request, redirect
import queries as q

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/players')
def players():
    players = q.get_all_players()
    return render_template('players.html', players=players)

@app.route('/join', methods=["GET", "POST"])
def join():
    if request.method == "GET":
        # show the form
        return render_template('add_player.html')
    else:
        # process the form
        username = request.form.get('username')
        if not username or username.strip() == "":
            return redirect('/join')
        email = request.form.get('email')
        if email.strip() == "":
            email = None
        # now add the username and email to the datatbase
        player_id = q.add_player(username, email)
        if player_id < 0:
            #ERROR
            return f'ERROR, {email} is already taken!'
        # on a real app, we would probably want to flash a message
        return redirect('/players')

@app.route('/player/<int:p_id>')
def player_info(p_id):
    # get all the info for this specific player
    player = q.get_player_by_id(p_id)
    if player:
        return render_template('edit_player.html', player=player)
    else:
        return 'Sorry no player found!'

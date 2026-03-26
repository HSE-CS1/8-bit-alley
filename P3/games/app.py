from flask import Flask, render_template, request, redirect
import queries as q

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/players')
def players():
    # get all the players
    all_players = q.get_all_players()
    return render_template('players.html', all_players=all_players)

@app.route('/join', methods=["GET", "POST"])
def new_member():
    if request.method == "GET":
        # show the form
        return render_template('add_player.html')
    else:
        # process the form --> add the user to the database
        username = request.form.get("username")
        if not username or username.strip() == "":
            # in a real app we would want to flash a message
            return redirect('/join')
        email = request.form.get("email")
        if email.strip() == "":
            email = None
        player_id = q.add_player(username, email)
        if player_id < 0:
            err = 'SORRY That email is already taken'
            return render_template('error.html', message=err)
        else:
            # in real life we would want to flash a message
            return redirect('/players')

@app.route('/edit/<int:p_id>')
def edit_player(p_id):
    # we need to get all the info about this specific player
    player = q.get_player_by_id(p_id)
    if not player:
        return render_template('error.html', message=f'SORRY, player {p_id} not found')
    else:
        return render_template('edit_player.html', player=player)






from cs50 import SQL

db = SQL("sqlite:///gamers.db")


def get_all_players():
    sql = "SELECT * FROM players ORDER BY join_date DESC"
    players = db.execute(sql)
    # select statements return a list of dictionaries
    return players

def add_player(username, email):
    sql = "INSERT INTO players (username, email) VALUES (?, ?)"
    try:
        pk = db.execute(sql, username, email)
        # insert statements return the primary key of the new row
        return pk
    except ValueError as e:
        return -99


def get_player_by_id(p_id):
    sql = "SELECT * FROM players WHERE player_id = ?"
    players = db.execute(sql, p_id)
    if len(players) != 1:
        return False
    else:
        # should be a list of 1 player so return that dictionary
        return players[0]

from cs50 import SQL

db = SQL("sqlite:///gamers.db")

def get_all_players():
    sql = "SELECT * FROM players ORDER BY join_date DESC"
    players = db.execute(sql)
    # select statement return a list of dictionaries
    return players

def add_player(username, email):
    sql = "INSERT INTO players (username, email) VALUES (?, ?)"
    try:
        pk = db.execute(sql, username, email)
        # insert statements will return the primary key of the new row
        return pk
    except ValueError as e:
        return -99



# this will check if an email is already in the database
def is_unique_email(email_addr):
    sql = "SELECT email FROM players WHERE email = ?"
    emails = db.execute(sql, email_addr)
    if len(emails) == 0:
        return True
    else:
        return False



def get_player_by_id(p_id):
    sql = "SELECT * FROM players WHERE player_id = ?"
    players = db.execute(sql, p_id)
    #remember we expect a list of dictionaries
    if len(players) != 1:
        return None
    else:
        # return the one dictionary in the list (at index 0)
        return players[0]



from roll import roll_die
from win import winner
def start():
    p=roll_die()
    b=roll_die()
    print(f"Outcome obtained when player rolled the die🎲: {p}")
    print(f"Outcome obtained when bot rolled the die🎲: {b}")
    winner(p,b)
# start()
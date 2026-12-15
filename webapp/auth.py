# login_required und load_logged_in_user werden hierhin ausgelagert
# posts.py kann login_requried nicht aus app.py importieren, da in app.py schon posts importiert wird
import functools
from flask import g, session, flash, redirect, url_for
import database

# vor Requests sollen eingeloggte User aus Session geladen werden
def load_logged_in_user():
    # user_id wird in login() in session gespeichert, wenn User sich einloggt
    user_id = session.get('user_id')
    if user_id is None:
        #nicht eingeloggt
        g.user = None
    else:
        # g gilt nur für diesen einen Request, JOIN liefert Wohnheimnamen für das Profil
        g.user = database.get_db().execute(
            """SELECT 
                user.id,
                user.username,
                user.email,
                user.dormitory_id,
                user.status,
                user.is_verified,
                dormitory.name AS dormitory_name
            FROM user
            JOIN dormitory ON user.dormitory_id = dormitory.id
            WHERE user.id = ?;
            """,
            [user_id]
        ).fetchone()

# neuer decorator, sodass nur eingeloggte User die Route verwenden können, Decorator aus Flask Dokumentation
def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            flash('Bitte zuerst einloggen.', 'warning')
            return redirect(url_for('login'))
        return view(**kwargs)
    return wrapped_view
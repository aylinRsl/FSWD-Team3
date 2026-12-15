import os
import database 
import sqlite3
import auth, chat
from dotenv import load_dotenv
from auth import login_required
from forms import ChatMessageForm, ConfirmForm, ContactForm, RegistrationForm, LoginForm
from flask import Flask, abort, render_template, url_for, flash, redirect, session, g, request, jsonify
from flask_mail import Mail, Message
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import timedelta
from itsdangerous import URLSafeTimedSerializer, BadSignature
from pathlib import Path
from openapi_core import OpenAPI
from openapi_core.contrib.flask.decorators import FlaskOpenAPIViewDecorator
from flask_paginate import Pagination, get_page_args

load_dotenv()

#instance_relative_config=True: config.py liegt im Ordner instance, nicht im Repo
app = Flask(__name__, instance_relative_config=True)

assert app.static_folder is not None

openapi = OpenAPI.from_path(
    Path(app.static_folder) / "api" / "openapi.yaml"
)

openapi_validated = FlaskOpenAPIViewDecorator(
    openapi,
    response_cls=None
)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False

app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

mail = Mail(app)

#echter Key steht in instance/config.py -> nicht öffentlich im Repo
app.config['SECRET_KEY'] = 'dev'
app.config.from_pyfile('config.py', silent=True)

app.config.from_mapping(
    DATABASE=os.path.join(app.instance_path, 'studynet.sqlite'),
    #Gültigkeit des Session-Cookies: 14 Tage, sonst bis Browser geschlossen wird
    PERMANENT_SESSION_LIFETIME=timedelta(days=14)
)
app.cli.add_command(database.init_db)
app.teardown_appcontext(database.close_db)

# Feature "CRUD für Beiträge" Routen aus posts.py einbinden
import posts
app.register_blueprint(posts.bp)

# user laden -> Funktion steht in auth.py
app.before_request(auth.load_logged_in_user)

@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html')

# Hilfsfunktion für Verifizierungslink (zeitlich begrenzter Token)
def email_serializer():
    return URLSafeTimedSerializer(app.config['SECRET_KEY'])

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    db_con = database.get_db()

    # Wohnheime für das Dropdown laden
    dorms = db_con.execute('SELECT id, name FROM dormitory ORDER BY name;').fetchall()
    form.dormitory.choices = [(d['id'], d['name']) for d in dorms]

    if form.validate_on_submit():
        # gehashten Code des Wohnheims holen; ? als Platzhalter gegen SQLi
        dorm = db_con.execute(
            'SELECT verification_code FROM dormitory WHERE id = ?;',
            [form.dormitory.data]
        ).fetchone()

        # Wohnheim-Code gegen den gespeicherten Hash prüfen (DD-03)
        if not check_password_hash(dorm['verification_code'], form.verification_code.data):
            form.verification_code.errors.append('Falscher Wohnheim-Code.')
        else:
            email = form.email.data.lower() # einheitlich kleingeschrieben speichern
            try:
                # Account zunächst unverifiziert speichern (DD-04)
                db_con.execute(
                    'INSERT INTO user (username, email, password_hash, is_verified, dormitory_id) '
                    'VALUES (?, ?, ?, 0, ?);',
                    #Passwort nicht im Klartext, Werkzeug erzeugt einen scrypt Hash mit Salt
                    [form.username.data, email,
                     generate_password_hash(form.password.data), form.dormitory.data]
                )
                db_con.commit()
            except sqlite3.IntegrityError: # da username, email in der DB UNIQUE
                flash('Username oder Email ist bereits vergeben', 'warning')
            else:
                # Bestätigungslink mit signiertem Token verschicken
                token = email_serializer().dumps(email, salt='email-verify')
                # external=True: vollständige URL, damit mail Link direkt funktioniert
                link = url_for('verify_email', token=token, _external=True)
                msg = Message('StudyNet: E-Mail bestätigen',
                              recipients=[email],
                              body=f'Bitte bestätige deine E-Mail-Adresse: {link}')
                try:
                    mail.send(msg)
                except Exception:
                    # ohne Mail-Zugangsdaten: Link im Terminal ausgeben
                    print('Verifizierungslink:', link)
                flash('Registrierung erfolgreich. Bitte bestätige deine E-Mail über den Link.', 'success')
                return redirect(url_for('login'))
    #GET Anfrage oder fehlerhafte Eingabe: Formular mit Fehlermeldungen nochmal anzeigen
    return render_template('register.html', title='Registrieren', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        # User über email suchen
        user = database.get_db().execute(
            'SELECT id, password_hash, is_verified FROM user WHERE email = ?;',
            [form.email.data.lower()]
        ).fetchone()
        # gleiche Fehlermeldung wenn nicht existiert oder PW falsch: man weiß nicht, welche Mails registriert sind aus Sicherheitsgründen
        if user is None or not check_password_hash(user['password_hash'], form.password.data):
            flash('E-Mail oder Passwort ist falsch.', 'danger')
        # Passwort stimmt, aber Link wurde noch nicht geklickt
        elif not user['is_verified']:
            flash('Bitte bestätige deine E-Mail Adresse.', 'warning')
        else:
            session.clear()                             # alte Session-Daten verwerfen
            session['user_id'] = user['id']             # nur die ID in das signierte Cookie schreiben
            session.permanent = form.remember.data      # Häkchen -> 14 Tage, sonst bis Browser schließt
            flash('Erfolgreich eingeloggt.', 'success')
            return redirect(url_for('home'))
    return render_template('login.html', form=form)

#Wird aufgerufen, wenn jemand Link aus Mail öffnet
@app.route('/verify/<token>')
def verify_email(token):
    try:
        # Signatur und Alter (86400 = 24 Stunden), gibt Email zurück
        email = email_serializer().loads(token, salt='email-verify', max_age=86400)
    except BadSignature:
        #falscher oder abgelaufener Token
        flash('Link ungültig oder abgelaufen.', 'danger')
        return redirect(url_for('login'))
    # Wenn Token gültig ist: Account freischalten
    db_con = database.get_db()
    db_con.execute('UPDATE user SET is_verified = 1 WHERE email = ?;', [email])
    db_con.commit()
    flash('E-Mail bestätigt. Du kannst dich jetzt einloggen.', 'success')
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    # Session-Cookie leeren, beim nächsten Request ist g.user = None
    session.clear()
    flash('Du wurdest ausgeloggt.', 'info')
    return redirect(url_for('login'))

@app.route('/anfragen')
@login_required
def anfrage():
    db_con = database.get_db()

    page, per_page, offset = get_page_args( page_parameter= 'page', 
                                            per_page_parameter='per_page')

    per_page = 10
    offset= (page-1) * per_page
    
    kategorie = request.args.get('kategorie')
    categories = db_con.execute('SELECT name FROM category ORDER By name').fetchall()

    if kategorie and kategorie not in [c['name'] for c in categories]:
        flash('Diese Kategorie existiert nicht.', 'warning')
        return redirect(url_for('anfrage'))
  
    sql_query =""" SELECT 
                       post.id,
                       post.title,
                       post.description,
                       post.type,
                       post.reward_type,
                       post.reward_note,
                       post.created_at,
                       post.author_id,
                       category.name as category_name,
                       user.username
                    FROM post
                    JOIN category ON post.category_id = category.id
                    JOIN user ON post.author_id = user.id
                    WHERE post.status !='done'
                    AND post.dormitory_id = ?
                    And user.is_verified = 1
                """
    parameter = [g.user['dormitory_id']]

    if kategorie:
       sql_query += ' AND category.name = ?'
       parameter.append(kategorie)

    sql_query += ' ORDER BY post.created_at DESC'

    posts = db_con.execute(sql_query, parameter).fetchall()

    total = len(posts)
    posts = posts[offset:offset + per_page]

    pagination = Pagination( page=page, per_page=per_page, total=total, css_framework='bootstrap5')

    chat_form = ConfirmForm()

    return render_template('anfragen.html', posts=posts, kategorie= kategorie, categories= categories, chat_form=chat_form, pagination = pagination)

@app.route('/chat')
@login_required
def nachrichten():
    chats = chat.get_user_chats(g.user['id'])
    return render_template('chat.html', chats=chats)

@app.route('/chat/<int:chat_id>')
@login_required
def chat_detail(chat_id):
    if not chat.is_chat_participant(chat_id, g.user['id']):
        flash('Du hast keinen Zugriff auf diesen Chat.', 'danger')
        return redirect(url_for('nachrichten'))

    chats = chat.get_user_chats(g.user['id'])
    messages = chat.get_messages(chat_id)
    partner = chat.get_chat_partner(chat_id, g.user['id'])
    form = ChatMessageForm()

    return render_template('chat.html', chats=chats, messages=messages, partner=partner, active_chat_id=chat_id, form=form)

@app.route('/chat/<int:chat_id>/send', methods=['POST'])
@login_required
def send_chat_message(chat_id):
    if not chat.is_chat_participant(chat_id, g.user['id']):
        flash('Du hast keinen Zugriff auf diesen Chat.', 'danger')
        return redirect(url_for('nachrichten'))

    form = ChatMessageForm()
    if form.validate_on_submit():
        body = form.body.data.strip()
        if body:
            chat.send_message(chat_id, g.user['id'], body)

    return redirect(url_for('chat_detail', chat_id=chat_id))

@app.route('/chat/start/<int:post_id>', methods=['POST'])
@login_required
def start_chat(post_id):

    form = ConfirmForm()
    if not form.validate_on_submit():
        abort(400)
    post = database.get_db().execute(
        'SELECT author_id FROM post WHERE id = ? AND dormitory_id = ?;',
        (post_id, g.user['dormitory_id'])
    ).fetchone()
    if post is None:
        flash('Diese Anfrage existiert nicht.', 'warning')
        return redirect(url_for('home'))

    partner_id = post['author_id']

    if partner_id == g.user['id']:
        flash('Du kannst dich nicht selbst kontaktieren.', 'warning')
        return redirect(url_for('home'))
    conversation = chat.get_or_create_chat(g.user['id'], partner_id)

    return redirect(url_for('chat_detail', chat_id=conversation['id']))

@app.route('/profile')
@login_required
def profile():
    sql_query = (
        'SELECT post.id, post.title, post.type '
        'FROM post '
        'WHERE post.author_id = ?'
    )
    parameters = [g.user['id']]

    sql_query += ' ORDER BY post.created_at DESC, post.id DESC'

    posts = database.get_db().execute(sql_query, parameters).fetchall()

    requests = [post for post in posts if post['type'] == 'request'][:3]
    offers = [post for post in posts if post['type'] == 'offer'][:3]
    chats = chat.get_user_chats(g.user['id'])[:3]

    if g.user['status'] == 'admin':
        dormitories = database.get_db().execute(
            'SELECT id, name FROM dormitory ORDER BY name;'
        ).fetchall()
    else:
        dormitories = database.get_db().execute(
            'SELECT id, name FROM dormitory WHERE id = ?;',
            (g.user['dormitory_id'],)
        ).fetchall()

    form = ConfirmForm()

    return render_template('profile.html', user=g.user, requests=requests, offers=offers, chats=chats, dormitories=dormitories, form=form)

@app.route('/profile/update-dormitory', methods=['POST'])
@login_required
def update_dormitory():
    if g.user['status'] != 'admin':
        flash('Du hast keine Berechtigung, das Wohnheim zu ändern.', 'danger')
        return redirect(url_for('profile'))

    form = ConfirmForm()
    if not form.validate_on_submit():
        abort(400)

    dormitory_id = request.form.get('dormitory_id', type=int)
    database.get_db().execute(
        'UPDATE user SET dormitory_id = ? WHERE id = ?;',
        (dormitory_id, g.user['id'])
    )
    database.get_db().commit()

    flash('Dein Wohnheim wurde erfolgreich geändert.', 'success')
    return redirect(url_for('profile'))

@app.route('/delete-account', methods=['POST'])
@login_required
def delete_account():
    form = ConfirmForm()
    if not form.validate_on_submit():
        abort(400)

    if request.form.get('confirm_delete') != 'yes':
        flash('Bitte bestätige zuerst die Kontoanonymisierung.', 'warning')
        return redirect(url_for('profile'))
    
    user_id = g.user['id']
    database.delete_user(user_id)
    session.clear()

    flash('Dein Konto wurde erfolgreich gelöscht.', 'success')
    return redirect(url_for('home'))

# Statische Seiten im Footer / Nav
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/kontaktformular', methods=['GET', 'POST'])
def kontaktformular():
    form = ContactForm()
    if form.validate_on_submit():
        email = form.email.data
        subject = form.subject.data
        message = form.message.data
        
        admin = database.get_db().execute(
            """
            SELECT email
            FROM user
            WHERE status = 'admin';
            """
        ).fetchone()

        if admin is None:
            flash('Der Administrator konnte nicht gefunden werden.', 'danger')
            return redirect(url_for('kontaktformular'))

        # E-Mail an den Administrator senden
        msg = Message(subject=subject, 
                      recipients=[admin['email']],
                      reply_to=email,
                      body=f"""
                        Von: {email}
                        Betreff: {subject}
                        Anliegen: {message}
                      """)
        try:
            mail.send(msg)
            flash('Deine Nachricht wurde gesendet!', 'success')

        except Exception:
            flash('E-Mail konnte nicht gesendet werden.', 'danger')
    return render_template('kontaktformular.html', form=form)

@app.route('/impressum')
def impressum():
    return render_template('impressum.html')

@app.route('/datenschutz')
def datenschutz():
    return render_template('datenschutz.html')

@app.route('/community-richtlinien')
def community_richtlinien():
    return render_template('community-richtlinien.html')

@app.route('/api/posts', methods=['GET'])
@login_required
@openapi_validated
def get_posts():
    posts = database.get_db().execute(
    """
    SELECT
        id,
        title,
        description,
        type,
        status,
        dormitory_id
    FROM post
    WHERE dormitory_id = ?;
    """,
    (g.user['dormitory_id'],)
    ).fetchall()

    return jsonify([dict(post) for post in posts])

@app.route('/api/posts/<int:post_id>', methods=['GET'])
@login_required
@openapi_validated
def get_post(post_id):
    post = database.get_db().execute(
    """
    SELECT
        id,
        title,
        description,
        type,
        status,
        dormitory_id
    FROM post
    WHERE dormitory_id = ?
    AND id = ?;
    """,
        (g.user['dormitory_id'], post_id)
    ).fetchone()

    if post is None:
        return jsonify({
            'error': 'Post not found'
        }), 404

    return jsonify(dict(post))
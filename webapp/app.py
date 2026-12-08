import os

from click import Path
import database 
import sqlite3
import auth, chat
from dotenv import load_dotenv
from auth import login_required
from forms import ContactForm, RegistrationForm, LoginForm
from flask import Flask, render_template, url_for, flash, redirect, session, g, request
from flask_mail import Mail, Message
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import timedelta

load_dotenv()

app = Flask(__name__)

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

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    db_con = database.get_db()
    
    dorms = db_con.execute('SELECT id, name FROM dormitory ORDER BY name;').fetchall()
    form.dormitory.choices = [(d['id'], d['name']) for d in dorms]
    
    if form.validate_on_submit():
        dorm = db_con.execute(
            'SELECT verification_code FROM dormitory WHERE id = ?;',
            [form.dormitory.data]
        ).fetchone()
        
        if not check_password_hash(dorm['verification_code'], form.verification_code.data):
            form.verification_code.errors.append('Falscher Wohnheim-Code.')
        else:
            try:
                db_con.execute(
                    'INSERT INTO user (username, email, password_hash, is_verified, dormitory_id) '
                    'VALUES (?, ?, ?, 1, ?);',
                    [form.username.data, form.email.data.lower(),
                    generate_password_hash(form.password.data), form.dormitory.data]
                )
                db_con.commit()
                flash('Registrierung erfolgreich. Bitte einloggen.', 'success')
                return redirect(url_for('login'))
            except sqlite3.IntegrityError:
                flash('Username oder Email ist bereits vergeben', 'warning')
                
    return render_template('register.html', title='Registrieren', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = database.get_db().execute(
            'SELECT id, password_hash FROM user WHERE email = ?;',
            [form.email.data.lower()]
        ).fetchone()
        if user is None or not check_password_hash(user['password_hash'], form.password.data):
            flash('E-Mail oder Passwort ist falsch.', 'danger')
        else:
            session.clear()
            session['user_id'] = user['id']
            session.permanent = form.remember.data
            flash('Erfolgreich eingeloggt.', 'success')
            return redirect(url_for('home'))
    return render_template('login.html', form=form)

@app.route('/logout')
def logout():
    session.clear()
    flash('Du wurdest ausgeloggt.', 'info')
    return redirect(url_for('login'))

@app.route('/anfragen')
@login_required
def anfrage():
    db_con = database.get_db()
  
    sql_query =""" SELECT * 
                    FROM post
                    JOIN category ON post.category_id = category.id
                    JOIN user ON post.author_id = user.id
                    WHERE post.status !='done'
                    AND post.dormitory_id = ?
                """
    kategorie = request.args.get('kategorie')
    parameter = [g.user['dormitory_id']]

    if kategorie:
       sql_query += ' AND category.name = ?'
       parameter.append(kategorie)

    sql_query += ' ORDER BY post.created_at DESC'

    posts = db_con.execute(sql_query, parameter).fetchall()

    return render_template('anfragen.html', posts=posts, kategorie= kategorie)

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

    return render_template('chat.html', chats=chats, messages=messages, partner=partner, active_chat_id=chat_id)

@app.route('/chat/<int:chat_id>/send', methods=['POST'])
@login_required
def send_chat_message(chat_id):
    if not chat.is_chat_participant(chat_id, g.user['id']):
        flash('Du hast keinen Zugriff auf diesen Chat.', 'danger')
        return redirect(url_for('nachrichten'))

    body = request.form['body'].strip()
    if not body:
        flash('Deine Nachricht darf nicht leer sein.', 'warning')
        return redirect(url_for('chat_detail', chat_id=chat_id))

    chat.send_message(chat_id, g.user['id'], body)

    return redirect(url_for('chat_detail', chat_id=chat_id))

@app.route('/chat/start/<int:post_id>')
@login_required
def start_chat(post_id):
    post = database.get_db().execute(
        'SELECT author_id FROM post WHERE id = ?;',
        (post_id,)
    ).fetchone()
    if post is None:
        flash('Diese Anfrage existiert nicht mehr.', 'warning')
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
    print("PROFILE ROUTE REACHED!")
    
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

    return render_template('profile.html', user=g.user, requests=requests, offers=offers, chats=chats)

@app.route('/delete-account', methods=['POST'])
@login_required
def delete_account():
    user_id = g.user['id']
    database.anonymize_user(user_id)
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
                      body=f""""
                        Von: {email}
                        Betreff: {subject}
                        Anliegen: {message}
                      """)
        mail.send(msg)
        flash('Deine Nachricht wurde gesendet!', 'success')
        return redirect(url_for('kontaktformular'))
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


from flask import jsonify
from pathlib import Path
from openapi_core import OpenAPI
from openapi_core.contrib.flask.decorators import FlaskOpenAPIViewDecorator

assert app.static_folder is not None
openapi = OpenAPI.from_path(Path(app.static_folder) / "api" / "openapi.yaml")
openapi_validated = FlaskOpenAPIViewDecorator(openapi, response_cls=None)

def todo_to_dict(todo):
    return {
        'id': todo.id,
        'complete': todo.complete,
        'description': todo.description,
    }

app.config.from_mapping(TODO_API_TOKEN='my-secret-token')

from functools import wraps
from hmac import compare_digest

def auth_required(func):
   @wraps(func)
   def wrapper(*args, **kwargs):
       scheme, _, token = request.headers.get('Authorization', '').partition(' ')
       if (scheme.lower() != 'bearer' or not token or
                not compare_digest(token.encode(), app.config['TODO_API_TOKEN'].encode())):
           return api_error(
               'Unauthorized', 401, 'Missing or invalid bearer token',
               {'WWW-Authenticate': 'Bearer realm="todo-api"'},
            )
       return func(*args, **kwargs)
   return wrapper


def api_error(title, status, detail, headers=None):
    return {
        'title': title,
        'status': status,
        'detail': detail,
    }, status, headers or {}

@app.route('/api/todos/', methods=['POST'])
@openapi_validated  # (1.)
def create_todo():
    data = request.openapi.body  # (2.)
    todo = Todo(
        complete=data.get('complete', False),
        description=data['description'],
    )
    db.session.add(todo)
    db.session.commit()

    return todo_to_dict(todo), 201, {  # (3.)
        'Location': url_for('get_todo', todoId=todo.id)  # (4.)
    }

@app.route('/api/todos/<int:todoId>')  # (5.)
@openapi_validated
def get_todo(todoId):
    todo = db.session.get(Todo, todoId)
    if todo is None:
        return api_error('Not found', 404, 'No such to-do item.')
    return todo_to_dict(todo)

def todo_page(stmt, endpoint):
    params = request.openapi.parameters.query
    complete = params.get('complete')  # (1.)
    limit = params.get('limit', 5)
    cursor = params.get('cursor')

    context = {
        'endpoint': endpoint,
        'complete': complete,
        'limit': limit,
    }
    
    if complete is not None:
        stmt = stmt.where(Todo.complete == complete)

    if cursor is not None:  # (2.)
        try:
            data = cursor_serializer.loads(cursor)
            if data['context'] != context:
                raise ValueError('Cursor belongs to a different query')
            stmt = stmt.where(Todo.id > data['after'])
        except (BadData, ValueError, KeyError, TypeError):
            return api_error('Invalid cursor', 400,
                             'Use a cursor from the pagination links.')

    stmt = stmt.order_by(Todo.id).limit(limit + 1)  # (3.)
    todos = db.session.execute(stmt).scalars().all()
    has_next = len(todos) > limit
    todos = todos[:limit]

    def page_url(cursor=None):
        args = {'limit': limit}
        if complete is not None:
            args['complete'] = str(complete).lower()
        if cursor is not None:
            args['cursor'] = cursor
        return url_for(endpoint, _external=True, **args)  # (4.)

    next_cursor = None
    if has_next:
        next_cursor = cursor_serializer.dumps({
            'context': context,
            'after': todos[-1].id,
        })

    return {  # (5.)
        'query': {'complete': complete, 'limit': limit},
        'items': [todo_to_dict(todo) for todo in todos],
        'self': page_url(cursor),
        'next': page_url(next_cursor) if has_next else None,
        'prev': None,
    }

@app.route('/api/todos/')
@openapi_validated
def list_todos():
    return todo_page(db.select(Todo), 'list_todos')

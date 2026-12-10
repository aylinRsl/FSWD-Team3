import os
import sqlite3
import click
import secrets
from flask import current_app, g
from werkzeug.security import generate_password_hash

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
        current_app.config['DATABASE'],
        detect_types= sqlite3.PARSE_DECLTYPES
    )
        g.db.row_factory = sqlite3.Row
        g.db.execute('Pragma foreign_keys = ON;')
    return g.db

def close_db(e=None):
    db = g.pop('db' , None)
    if db is not None:
        db.close()

@click.command('init-db')
def init_db():
    try:
        os.makedirs(current_app.instance_path)
    except OSError:
        pass
    db = get_db()
    with current_app.open_resource('sql/drop_tables.sql') as f:
        db.executescript(f.read().decode('utf8'))
    with current_app.open_resource('sql/create_tables.sql') as f:
        db.executescript(f.read().decode('utf8'))
    click.echo('Database has been initialized.')

    with current_app.open_resource('sql/insert_base_data.sql') as f:
        db.executescript(f.read().decode('utf8'))
        
def anonymize_user(user_id):
    db = get_db()

    new_username = f"deleted_{user_id}"
    new_email = f"deleted_{user_id}@studynet.de"

    random_password = secrets.token_urlsafe(32)
    new_password_hash = generate_password_hash(random_password)

    db.execute(
        """
        UPDATE user
        SET
            username = ?,
            email = ?,
            password_hash = ?,
            bio = NULL,
            is_verified = 0
        WHERE id = ?;
        """,
        (new_username, new_email, new_password_hash, user_id)
    )

    db.commit()
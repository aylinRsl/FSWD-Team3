"""
Eingeloggte Bewohner*innen können eigene Beiträge erstellen, anzeigen,
bearbeiten, auf "erledigt" setzen und löschen.
"""
from flask import (Blueprint, abort, flash, g, redirect, render_template,
                   request, url_for)
from auth import login_required
from database import get_db
from forms import ConfirmForm, PostForm

# Alle URLs dieses Blueprints beginnen mit /beitraege
bp = Blueprint('posts', __name__, url_prefix='/beitraege')   

def get_category_choices():
    """Liest alle Kategorien für das Auswahlfeld aus der DB."""
    rows = get_db().execute('SELECT id, name FROM category ORDER BY name').fetchall()
    choices = []
    for row in rows:
        choices.append((row['id'], row['name']))
    return choices


def get_own_post(post_id):
    """Lädt einen Beitrag. 404 = gibt es nicht, 403 = gehört jemand anderem."""
    post = get_db().execute('SELECT * FROM post WHERE id = ?', (post_id,)).fetchone()
    if post is None:
        abort(404)
    if post['author_id'] != g.user['id']:
        abort(403)
    return post

PER_PAGE = 10
# READ: eigene Beiträge (optional gefiltert: ?typ=request oder ?typ=offer)
@bp.route('/meine', defaults={'seite': 1})
@bp.route('/meine/seite/<int:seite>')
@login_required
def my_posts(seite):
    if seite < 1:
        abort(404)

    post_type = request.args.get('typ')
    sql = ('SELECT p.id, p.title, p.description, p.type, p.status, '
           '       p.reward_type, p.reward_note, p.created_at, '
           '       c.name AS category_name '
           'FROM post p JOIN category c ON p.category_id = c.id '
           'WHERE p.author_id = ?')
    params = [g.user['id']]
    if post_type in ('request', 'offer'):
        sql += ' AND p.type = ?'
        params.append(post_type)
    sql += ' ORDER BY p.created_at DESC, p.id DESC'
    sql += ' LIMIT ? OFFSET ?'
    params.append(PER_PAGE + 1)
    params.append((seite - 1) * PER_PAGE)

    posts = get_db().execute(sql, params).fetchall()
    has_next = len(posts) > PER_PAGE
    posts = posts[:PER_PAGE]
    return render_template('posts/my_posts.html', posts=posts,
                           post_type=post_type, csrf_form=ConfirmForm(),
                           seite=seite, has_next=has_next)

# CREATE: neuen Beitrag anlegen
@bp.route('/neu', methods=['GET', 'POST'])
@login_required
def create():
    form = PostForm()
    form.category_id.choices = get_category_choices()

 
    if request.method == 'GET' and request.args.get('typ') in ('request', 'offer'):
        form.type.data = request.args.get('typ')

    if form.validate_on_submit():
        db = get_db()
        db.execute(
            'INSERT INTO post (title, description, type, reward_type, '
            '                  reward_note, author_id, dormitory_id, category_id) '
            'VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            (form.title.data, form.description.data, form.type.data,
             form.reward_type.data, form.reward_note.data,
             g.user['id'], g.user['dormitory_id'], form.category_id.data)
        )   
        db.commit()
        flash('Dein Beitrag wurde veröffentlicht.', 'success') 
        return redirect(url_for('posts.my_posts'))

    return render_template('posts/form.html', form=form, heading='Anfrage erstellen',
                           button_text='Anfrage veröffentlichen')



# UPDATE: eigenen Beitrag bearbeiten
@bp.route('/<int:post_id>/bearbeiten', methods=['GET', 'POST'])
@login_required

def edit(post_id):
    post = get_own_post(post_id)
    form = PostForm(data=post)
    form.category_id.choices = get_category_choices()

    if request.method == 'GET':
        return render_template('posts/form.html', form=form, post=post,
                               heading='Beitrag bearbeiten',
                               button_text='Änderungen speichern')

    if form.validate():
        db = get_db()
        db.execute(
            'UPDATE post SET title = ?, description = ?, type = ?, reward_type = ?, '
            '                reward_note = ?, category_id = ? '
            'WHERE id = ? AND author_id = ?',
            (form.title.data, form.description.data, form.type.data,
             form.reward_type.data, form.reward_note.data, form.category_id.data,
             post_id, g.user['id'])
        )
        db.commit()
        flash('Dein Beitrag wurde aktualisiert.', 'success')
        return redirect(url_for('posts.my_posts'))
    else:
        flash('Beitrag wurde nicht geändert: ungültige Eingabe.', 'warning')
        return redirect(url_for('posts.edit', post_id=post_id))

# UPDATE: Status offen <-> erledigt
@bp.route('/<int:post_id>/status', methods=['POST'])
@login_required
def toggle_status(post_id):

    post = get_own_post(post_id)
    if not ConfirmForm().validate_on_submit():   # prüft das CSRF-Token
        abort(400)

    if post['status'] == 'open':
        new_status = 'done'
    else:
        new_status = 'open'

    db = get_db()
    db.execute('UPDATE post SET status = ? WHERE id = ? AND author_id = ?',
               (new_status, post_id, g.user['id']))
    
    db.commit()
    flash('Status wurde geändert.', 'info')
    return redirect(url_for('posts.my_posts'))

# eigenen Beitrag löschen 
@bp.route('/<int:post_id>/loeschen', methods=['GET', 'POST'])
@login_required
def delete(post_id):
    post = get_own_post(post_id)
    db = get_db()

    form = ConfirmForm()
    if form.validate_on_submit():
        db.execute('DELETE FROM post WHERE id = ? AND author_id = ?', (post_id, g.user['id']))
        db.commit()
        flash('Dein Beitrag wurde gelöscht.', 'success')
        return redirect(url_for('posts.my_posts'))

    return render_template('posts/delete.html', post=post, form=form)  

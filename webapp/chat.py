import database
from database import get_db

def get_or_create_chat(user1_id, user2_id):
    db = get_db()
    if user1_id == user2_id:
        return None
    user1_id, user2_id = sorted([user1_id, user2_id])
    chat = db.execute(
        'SELECT id FROM chat WHERE user1_id = ? AND user2_id = ?;',
        (user1_id, user2_id)
    ).fetchone()
    if chat is None:
        db.execute(
            'INSERT INTO chat (user1_id, user2_id) VALUES (?, ?);',
            (user1_id, user2_id)
        )
        db.commit()
        chat = db.execute(
            'SELECT id FROM chat WHERE user1_id = ? AND user2_id = ?;',
            (user1_id, user2_id)
        ).fetchone()

    return chat

def send_message(chat_id, sender_id, body):
    db = get_db()
    db.execute(
        """
        INSERT INTO message (chat_id, sender_id, body)
        VALUES (?, ?, ?);
        """,
        (chat_id, sender_id, body)
    )
    db.commit()

def get_messages(chat_id):
    db = get_db()

    messages = db.execute(
        """
        SELECT
            message.id,
            message.body,
            message.created_at,
            message.is_read,
            message.sender_id,
            user.username AS sender_name
        FROM message
        JOIN user ON message.sender_id = user.id
        WHERE message.chat_id = ?
        ORDER BY message.created_at ASC, message.id ASC;
        """,
        (chat_id,)
    ).fetchall()

    return messages

def is_chat_participant(chat_id, user_id):
    db = get_db()
    chat = db.execute(
        """
        SELECT id
        FROM chat
        WHERE id = ?
        AND (user1_id = ? OR user2_id = ?);
        """,
        (chat_id, user_id, user_id)
    ).fetchone()    
    return chat is not None

def get_user_chats(user_id):
    db = get_db()
    chats = db.execute(
        """
        SELECT
            chat.id AS chat_id,
            CASE
                WHEN chat.user1_id = ? THEN user2.username
                ELSE user1.username
            END AS partner_name,
            CASE
                WHEN chat.user1_id = ? THEN chat.user2_id
                ELSE chat.user1_id
            END AS partner_id,
            (
                SELECT message.body
                FROM message
                WHERE message.chat_id = chat.id
                ORDER BY message.created_at DESC, message.id DESC
                LIMIT 1
            ) AS last_message,
            (
                SELECT message.created_at
                FROM message
                WHERE message.chat_id = chat.id
                ORDER BY message.created_at DESC, message.id DESC
                LIMIT 1
            ) AS last_message_at
        FROM chat
        JOIN user AS user1 ON chat.user1_id = user1.id
        JOIN user AS user2 ON chat.user2_id = user2.id
        WHERE chat.user1_id = ? OR chat.user2_id = ?
        ORDER BY COALESCE(last_message_at, chat.created_at) DESC;
        """,
        (user_id, user_id, user_id, user_id)
    ).fetchall()
    return chats

def get_chat_partner(chat_id, user_id):
    db = get_db()
    partner = db.execute(
        """
        SELECT
            user.id,
            user.username
        FROM chat
        JOIN user ON (
            user.id = chat.user1_id OR user.id = chat.user2_id
        )
        WHERE chat.id = ?
        AND user.id != ?;
        """,
        (chat_id, user_id)
    ).fetchone()
    return partner
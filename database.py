
import sqlite3
import os

DATABASE_NAME = os.path.join(
    os.path.dirname(__file__),
    'vibe.db'
)


def init_db():
    """Создание таблиц базы данных."""

    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys = ON")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            total INTEGER NOT NULL,
            status TEXT DEFAULT 'Новый'
        )
    """)

    columns = connection.execute(
        "PRAGMA table_info(orders)"
    ).fetchall()

    if not any(column[1] == 'status' for column in columns):
        connection.execute("""
            ALTER TABLE orders
            ADD COLUMN status TEXT DEFAULT 'Новый'
        """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            price INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            subtotal INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id)
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            phone TEXT NOT NULL DEFAULT '',
            address TEXT NOT NULL DEFAULT ''
        )
    """)

    columns = connection.execute(
        "PRAGMA table_info(users)"
    ).fetchall()

    if not any(column[1] == 'phone' for column in columns):
        connection.execute("""
            ALTER TABLE users
            ADD COLUMN phone TEXT NOT NULL DEFAULT ''
        """)

    if not any(column[1] == 'address' for column in columns):
        connection.execute("""
            ALTER TABLE users
            ADD COLUMN address TEXT NOT NULL DEFAULT ''
        """)
    connection.commit()
    connection.close()



def save_order(name, phone, address, products, total):
    """Сохранение заказа и его товаров."""

    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO orders (name, phone, address, total)
        VALUES (?, ?, ?, ?)
    """, (name, phone, address, total))

    order_id = cursor.lastrowid

    for item in products:
        cursor.execute("""
            INSERT INTO order_items (
                order_id,
                product_name,
                price,
                quantity,
                subtotal
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            order_id,
            item['name'],
            item['price'],
            item['quantity'],
            item['subtotal']
        ))

    connection.commit()
    connection.close()

    return order_id


def get_all_orders():
    """Получение всех заказов из базы данных."""

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    orders = connection.execute("""
        SELECT * FROM orders
        ORDER BY id DESC
    """).fetchall()

    result = []

    for order in orders:
        items = connection.execute("""
            SELECT * FROM order_items
            WHERE order_id = ?
        """, (order['id'],)).fetchall()

        result.append({
            'id': order['id'],
            'name': order['name'],
            'phone': order['phone'],
            'address': order['address'],
            'total': order['total'],
            'status': order['status'],
            'items': [dict(item) for item in items]
        })

    connection.close()

    return result
def create_user(name, email, password_hash, phone, address):
    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute("""
        INSERT INTO users (name, email, password_hash, phone, address)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, password_hash, phone, address))

    connection.commit()
    connection.close()


def get_user_by_email(email):
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    user = connection.execute("""
        SELECT * FROM users WHERE email = ?
    """, (email,)).fetchone()

    connection.close()

    return user

def get_user_by_id(user_id):
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    user = connection.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    connection.close()
    return user


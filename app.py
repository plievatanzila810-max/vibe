from flask import Flask, render_template, redirect, url_for, request, session
from database import init_db, save_order, get_all_orders, create_user, get_user_by_email, get_user_by_id
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.secret_key = 'vibe_secret_key_2026'
init_db()

products = [
    {
        "id": 1,
        "name": "Топ",
        "price": 1000,
        "category": "Женская одежда",
        "image": "top.jpg"
    },
    {
        "id": 2,
        "name": "Футболка",
        "price": 1200,
        "category": "Женская одежда",
        "image": "t-shirt.jpg"
    },
    {
        "id": 3,
        "name": "Лонгслив",
        "price": 1200,
        "category": "Женская одежда",
        "image": "long.png"
    },
    {
        "id": 4,
        "name": "Худи Oversize",
        "price": 3500,
        "category": "Женская одежда",
        "image": "hhh.jpg"
    },
    {
        "id": 5,
        "name": "Бегги джинсы",
        "price": 2800,
        "category": "Женская одежда",
        "image": "beggi.jpg"
    },
    {
        "id": 6,
        "name": "Юбка джинс",
        "price": 1200,
        "category": "Женская одежда",
        "image": "skirt.jpg"
    },
    {
        "id": 7,
        "name": "Кожаная куртка",
        "price": 6500,
        "category": "Женская одежда",
        "image": "jaket.jpg"
    },
    {
        "id": 8,
        "name": "Бомбер",
        "price": 1200,
        "category": "Женская одежда",
        "image": "bomber.jpg"
    },
    {
        
        "id": 9,
        "name": "Куртка замш",
        "price": 3500,
        "category": "Женская одежда",
        "image": "jacket2.jpg"
    },
    {
        "id": 10,
                "name": "Пальто жакет",
                "price": 2100,
                "category": "Женская одежда",
                "image": "coat.jpg"
    },
    {
        "id": 11,
                "name": "Юбка",
                "price": 2000,
                "category": "Женская одежда",
                "image": "skiert2.jpg"
    },
    {
        "id": 12,
                "name": "Юбка",
                "price": 2000,
                "category": "Женская одежда",
                "image": "skirt3.jpg"
    },
    {
        "id": 14,
                "name": "Плащ",
                "price": 4500,
                "category": "Женская одежда",
                "image": "плащ.jpg"
    },
    {
        "id": 15,
                "name": "Платье кимоно",
                "price": 3500,
                "category": "Женская одежда",
                "image": "платье кимоно.jpg"
    },
    {"id": 16,
            "name": "Юбка с кружевом",
            "price": 2500,
            "category": "Женская одежда",
            "image": "юбка для айши.jpg"
    },
    {
        "id": 17,
                "name": "Юбка на завясках",
                "price": 2500,
                "category": "Женская одежда",
                "image": "юбка пикми.png"
    },
    {
        "id": 18,
                "name": "Джинсы",
                "price": 2450,
                "category": "Женская одежда",
                "image": "джинсы.jpg"
    },
    {"id": 19,
            "name": "Джинсы с кружевом",
            "price": 3000,
            "category": "Женская одежда",
            "image": "джинсы с кружевами.jpg"
    },
    {
        "id": 20,
                "name": "Платье голубое",
                "price": 3000,
                "category": "Женская одежда",
                "image": "платье2.jpg"
    },
    {
        "id": 21,
                "name": "Костюм брючный",
                "price": 4600,
                "category": "Женская одежда",
                "image": "костюм.jpg"
    },
    {"id": 22,
            "name": "Костюм брючный",
            "price": 5000,
            "category": "Женская одежда",
            "image": "очень классный костюм.png"
    },
    {
        "id": 23,
                "name": "Японский костюм",
                "price": 4500,
                "category": "Женская одежда",
                "image": "японский костюм.jpg"
    },
    {
        "id": 24,
                "name": "Юбочный костюм",
                "price": 4500,
                "category": "Женская одежда",
                "image": "юбочный костюм.jpg"
    },
    {
        "id": 25,
                "name": "Платье желтое",
                "price": 3000,
                "category": "Женская одежда",
                "image": "платье для айши.jpg"
    },
    {
        "id": 26,
                "name": "Платье с цветочками",
                "price": 3500,
                "category": "Женская одежда",
                "image": "платье с цветочками.jpg"
    },
    {
        "id": 27,
                "name": "Сарафан в клетку",
                "price": 2500,
                "category": "Женская одежда",
                "image": "сарафан в клетку.jpg"
    },
    {
        "id": 28,
                "name": "Сарафан",
                "price": 2000,
                "category": "Женская одежда",
                "image": "сарафан на тонких лямках.jpg"
    },
    {
        "id": 29,
                "name": "Сарафан",
                "price": 2000,
                "category": "Женская одежда",
                "image": "сарафан белый.jpg"
    },
]

cart = {}


@app.route('/')
def home():
    return render_template('index.html', products=products)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/catalog')
def catalog():
    return render_template('catalog.html', products=products)


@app.route('/product/<int:product_id>')
def product(product_id):
    selected_product = next(
        (item for item in products if item['id'] == product_id), None
    )

    if selected_product is None:
        return "Товар не найден", 404

    return render_template('product.html', product=selected_product)


@app.route('/cart')
def view_cart():
    cart_products = []

    for item in products:
        quantity = cart.get(item['id'], 0)

        if quantity > 0:
            cart_item = item.copy()
            cart_item['quantity'] = quantity
            cart_item['subtotal'] = item['price'] * quantity

            cart_products.append(cart_item)

    total = sum(item['subtotal'] for item in cart_products)

    return render_template(
        'cart.html',
        products=cart_products,
        total=total
    )


@app.route('/add-to-cart/<int:product_id>')
def add_to_cart(product_id):
    if any(item['id'] == product_id for item in products):
        cart[product_id] = cart.get(product_id, 0) + 1

    return redirect(url_for('view_cart'))

@app.route('/remove-from-cart/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    cart.pop(product_id, None)

    return redirect(url_for('view_cart'))

@app.route('/update-cart/<int:product_id>', methods=['POST'])
def update_cart(product_id):
    quantity = request.form.get('quantity', type=int)

    if product_id in cart:
        if quantity is not None and quantity > 0:
            cart[product_id] = quantity
        else:
            cart.pop(product_id)

    return redirect(url_for('view_cart'))


@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if not cart:
        return redirect(url_for('view_cart'))

    # Заказ можно оформить только после входа в аккаунт
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Получаем данные покупателя из базы
    user = get_user_by_id(session['user_id'])

    if user is None:
        session.pop('user_id', None)
        session.pop('user_name', None)
        return redirect(url_for('login'))

    if not user['phone'] or not user['address']:
        return redirect(url_for('profile'))

    if request.method == 'POST':

        # Берём данные именно из регистрации
        name = user['name']
        phone = user['phone']
        address = user['address']

        order_products = []

        for item in products:
            quantity = cart.get(item['id'], 0)

            if quantity > 0:
                order_item = item.copy()
                order_item['quantity'] = quantity
                order_item['subtotal'] = item['price'] * quantity
                order_products.append(order_item)

        total = sum(item['subtotal'] for item in order_products)

        order_id = save_order(
            name, phone, address, order_products, total
        )

        cart.clear()

        return render_template(
            'order_success.html',
            order_id=order_id,
            name=name,
            phone=phone,
            address=address,
            products=order_products,
            total=total
        )

    return render_template('checkout.html', user=user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = get_user_by_email(email)

        if not user or not check_password_hash(user['password_hash'], password):
            return render_template('login.html', error='Неверная почта или пароль')

        session['user_id'] = user['id']
        session['user_name'] = user['name']

        return redirect(url_for('profile'))

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()

        if not all([name, email, password, phone, address]):
            return render_template(
                'register.html',
                error='Заполни все поля'
            )

        if get_user_by_email(email):
            return render_template(
                'register.html',
                error='Такая почта уже зарегистрирована'
            )

        password_hash = generate_password_hash(password)

        create_user(name, email, password_hash, phone, address)

        user = get_user_by_email(email)
        session['user_id'] = user['id']
        session['user_name'] = user['name']

        return redirect(url_for('profile'))

    return render_template('register.html')

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = get_user_by_id(session['user_id'])

    if user is None:
        session.pop('user_id', None)
        session.pop('user_name', None)
        return redirect(url_for('login'))

    return render_template('profile.html', user=user)


@app.route('/admin/orders')
def admin_orders():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))

    orders = get_all_orders()
    return render_template('admin_orders.html', orders=orders)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('user_name', None)

    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)

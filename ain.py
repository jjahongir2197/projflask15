from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///food.db'

db = SQLAlchemy(app)

# ================= MODELS =================

class Food(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    food_name = db.Column(
        db.String(200),
        nullable=False
    )

    price = db.Column(
        db.Integer,
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )

    def __repr__(self):
        return self.food_name

class Order(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    customer_name = db.Column(
        db.String(200),
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        nullable=False
    )

    total_price = db.Column(
        db.Integer,
        nullable=False
    )

    food_id = db.Column(
        db.Integer,
        db.ForeignKey('food.id'),
        nullable=False
    )

# ================= ROUTES =================

@app.route('/')
def home():

    foods = Food.query.all()

    return render_template(
        'foods.html',
        foods=foods
    )

@app.route('/add-food', methods=['GET', 'POST'])
def add_food():

    if request.method == 'POST':

        food_name = request.form['food_name']
        price = request.form['price']
        category = request.form['category']

        food = Food(
            food_name=food_name,
            price=price,
            category=category
        )

        db.session.add(food)
        db.session.commit()

        return redirect('/')

    return render_template('add_food.html')

@app.route('/order/<int:id>', methods=['GET', 'POST'])
def order_food(id):

    food = Food.query.get_or_404(id)

    if request.method == 'POST':

        customer_name = request.form['customer_name']
        quantity = int(request.form['quantity'])

        total_price = quantity * food.price

        order = Order(
            customer_name=customer_name,
            quantity=quantity,
            total_price=total_price,
            food_id=food.id
        )

        db.session.add(order)
        db.session.commit()

        return redirect('/')

    return render_template(
        'order_food.html',
        food=food
    )

@app.route('/delete-food/<int:id>')
def delete_food(id):

    food = Food.query.get_or_404(id)

    db.session.delete(food)
    db.session.commit()

    return redirect('/')

# ================= MAIN =================

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)

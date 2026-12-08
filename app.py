from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from models import db, Review
import datetime
import os 

# On Vercel only /tmp is writable, so the SQLite database lives there (demo: data is temporary).
app = Flask(__name__, instance_path='/tmp/instance' if os.environ.get('VERCEL') else None)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reviews.db'
app.config['SECRET_KEY'] = 'secret123'

db.init_app(app)

with app.app_context():
    db.create_all()
    print("Database created successfully!")


admin = Admin(app, name='Reviews Admin')
admin.add_view(ModelView(Review, db.session))


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/restaurant')
def restaurant_page():
    return render_template('restaurant.html')


@app.route('/add_review', methods=['GET'])
def add_review_page():
    return render_template('add_review.html')


@app.route('/submit_review', methods=['POST'])
def submit_review():
    name = request.form.get('name', '').strip()
    restaurant = request.form.get('restaurant', '').strip()
    rating = request.form.get('rating', '').strip()
    comment = request.form.get('comment', '').strip()

    if not name or not restaurant or not rating or not comment:
        return "Invalid data. Please fill all fields."

    try:
        rating_int = int(rating)
    except ValueError:
        return "Rating must be a number between 1 and 5."

    if rating_int < 1 or rating_int > 5:
        return "Rating must be between 1 and 5."

    new_review = Review(
        name=name,
        restaurant=restaurant,
        rating=rating_int,
        comment=comment,
        created_at=str(datetime.datetime.now())
    )

    db.session.add(new_review)
    db.session.commit()

    return redirect(url_for('thank_you'))


@app.route('/thank_you')
def thank_you():
    return "<h2>Thank you for your review!</h2><a href='/'>Back to Home</a>"


@app.route('/about')
def about_page():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)



from flask import *
from base import app




@app.route('/')
def home():
    return render_template('home.html')

@app.route('/category')
def category():
    return render_template('addCategory.html')


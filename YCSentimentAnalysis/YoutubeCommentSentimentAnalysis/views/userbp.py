from flask import *
#import data.FinalClassifier
import os
import numpy as np
from PIL import Image
from views import preprocess

user_bp = Blueprint('user_bp', __name__)



@user_bp.route('/user')
def user():
    return render_template("user-login.html")

@user_bp.route('/user_home',  methods=['POST', 'GET'])
def user_home():
    msg = ''
    if request.form['adminUser'] == 'user' and request.form['adminPass'] == 'user':
        return render_template("index.html")
    else:
        msg = 'Incorrect username / password !'
    return render_template('user-login.html', msg=msg)

@user_bp.route('/logout')
def logout():
    return render_template("home.html")
from flask import *
#from app import create_app
import views.adminbp, views.userbp
import logging
from flask import Blueprint, render_template, request
from pymongo import MongoClient
from classifier import ClassiferSingleton


app = Flask(__name__)
app.register_blueprint(views.adminbp.admin_bp)
app.register_blueprint(views.userbp.user_bp)


client = MongoClient('mongo:27017')
mongo_db = client['analytics']
collection_analytics_v1 = mongo_db['analytics_v1']

#views = Blueprint('views', __name__, template_folder='templates', static_folder='static')

def create_app():
    #app = Flask(__name__, template_folder='templates')
    #app.register_blueprint(views)
    configure_logging()
    load_classifier()
    return app


def configure_logging():
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler()]
    )

def load_classifier():
    cs = ClassiferSingleton()
    cs.set_paths(model_path='finalized_model.sav', vectorizer_path='vectorizer.sav')

@app.route('/', methods=['GET', 'POST'])
def home():
    return render_template('home.html')


@app.route('/predict', methods=['GET', 'POST'])
#@views.route('/', methods=['GET', 'POST'])
def sentiment():
    link = False
    if request.method == "POST":
        link = request.form.get('videoQuery')
        ClassiferSingleton().make_analysis(link)
        link = link[link.rindex('?v=') + 3:]
    return render_template(
        template_name_or_list='index.html',
        link=link
    )


if __name__ == '__main__':
    app = create_app()
    app.run()

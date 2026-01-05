from flask import Flask
from flask_migrate import Migrate
from dotenv import load_dotenv
from .models.database import db
from .Config import Config
load_dotenv()


migrate = Migrate()

def create_app(Config=Config)->Flask:
    app = Flask(__name__)
    Config.config_app(app)


    db.init_app(app=app)
    migrate.init_app(app=app,db=db)


    return app




if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000, host="0.0.0.0")
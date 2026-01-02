from flask import Flask, jsonify, request
from flask_migrate import Migrate
from dotenv import load_dotenv
import os, traceback
from src.models.database import db
from src.Config import Config
load_dotenv()


migrate = Migrate()

def creat_app():
    try:
        app = Flask(__file__)
        Config.config_app(app)


        db.init_app(app=app)
        migrate.init_app(app=app)

        return app
        
    except Exception:
        traceback.print_exc()
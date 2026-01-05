from flask import Flask, jsonify
from dotenv import load_dotenv
import os
import traceback
from .routes.user_route import user_bp


load_dotenv()

class Config:
    @staticmethod
    def config_app(app:Flask)->None:

        DB_USER = os.getenv('DB_USER')
        DB_HOST = os.getenv('DB_HOST')
        DB_PORT = os.getenv('DB_PORT')
        DB_PASSWORD = os.getenv('DB_PASSWORD')
        DB_DATABASE = os.getenv('DB_DATABASE')
        
        app.config["SQLALCHEMY_DATABASE_URI"] = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_DATABASE}'

        app.config["SECRET_KEY"] = os.getenv('SECRET_KEY')        

        app.register_blueprint(user_bp)
        
    
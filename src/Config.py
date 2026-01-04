from flask import Flask, jsonify
from dotenv import load_dotenv
import os
import traceback

class Config:
    def config_app(app:Flask)->None:

        try:
            USER = os.getenv('USER')
            HOST = os.getenv('HOST')
            PORT = os.getenv('PORT')
            PASSWORD = os.getenv('PASSWORD')
            DATABASE = os.getenv('DATABASE')
            
            app.config["SQLALCHEMY_DATABASE_URI"] = f'mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}'

            app.config["secret_key"] = os.getenv('secret_key')        

           
        except Exception as error:
            traceback.print_exc()
            raise error
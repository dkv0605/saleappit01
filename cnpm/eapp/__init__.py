from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.secret_key = "bxqbuubdcunicniacxqnanxd?xcewcew/dwec"
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:Viet2006%40@localhost:3306/saledb?charset=utf8mb4"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = True
app.config['PAGE_SIZE'] = 4

db = SQLAlchemy(app=app)
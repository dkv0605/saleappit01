from flask_admin.contrib.sqla import ModelView
from eapp.model import Category, Product
from flask_admin import  Admin
from eapp import  app, db


admin = Admin(app=app, name="Ecomerce Admin")

class ProductView(ModelView):
    column_list = ['id', 'name', 'description', 'price']



admin.add_view(ModelView(Category,db.session))
admin.add_view(ProductView(Product,db.session))



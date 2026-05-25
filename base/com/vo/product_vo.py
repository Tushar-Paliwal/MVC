from base import db

class ProductVo(db.Model):
    __tablename__ = 'ProductTable'
    __table_args__ = {'extend_existing':True}

    product_id = db.Column('product_id',db.Integer, primary_key=True,autoincrement=True, nullable=False)
    product_name = db.Column('product_name',db.String(80), unique=True, nullable=False)
    product_price = db.Column('product_price',db.Float, nullable=False)
    product_quantity = db.Column('product_quantity',db.Integer, nullable=False)
    product_description = db.Column('product_description',db.Text, nullable=False)
    product_image = db.Column('product_image',db.Text, nullable=True)
    product_imagepath = db.Column('product_imagepath',db.Text, nullable=False)

    product_category_id = db.Column('productCategory_id',db.Integer, db.ForeignKey('category_table.category_id',ondelete='CASCADE', onupdate='CASCADE'),nullable=False)
    product_subcategory_id = db.Column('productSubcategory_id',db.Integer, db.ForeignKey('subcategory_table.subcategory_id',ondelete='CASCADE', onupdate='CASCADE'), nullable=False)

    def as_dict(self):
        return {
            'product_id': self.product_id,
            'product_name': self.product_name,
            'product_price': self.product_price,
            'product_quantity': self.product_quantity,
            'product_description': self.product_description,
            'product_image': self.product_image,
            'product_imagepath': self.product_imagepath
        }


db.create_all()
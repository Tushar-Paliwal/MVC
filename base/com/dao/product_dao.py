from sympy import Product

from base import db
from base.com.vo.category_vo import CategoryVo
from base.com.vo.sub_category_vo import SubCategoryVo
from base.com.vo.product_vo import ProductVo
class ProductDao:
    def insert_product(self, product_vo):
        db.session.add(product_vo)
        db.session.commit()

    def view_product(self):
        product_list = (db.session.query(CategoryVo,SubCategoryVo,ProductVo).filter(CategoryVo.category_id==ProductVo.product_category_id)
                        .filter(SubCategoryVo.subcategory_id==ProductVo.product_subcategory_id).all())
        return product_list

    def delete_product(self, product_id):
        product_vo = ProductVo.query.get(product_id)
        db.session.delete(product_vo)
        db.session.commit()

    def get_product_by_id(self, product_id):
        product_vo = ProductVo.query.get(product_id)
        return product_vo

    def update_product(self,product_vo):
        db.session.merge(product_vo)
        db.session.commit()













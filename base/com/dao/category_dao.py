from base import app, db
from base.com.vo.category_vo import CategoryVo


class CategoryDao:
    def insert(self,category_vo):
        db.session.add(category_vo)
        db.session.commit()

    def view(self):
        category_list = CategoryVo.query.all()
        return category_list

    def delete(self,category_id):
        category_vo = CategoryVo.query.get(category_id)
        db.session.delete(category_vo)
        db.session.commit()

    def get_category_by_id(self, category_id):
        return CategoryVo.query.get(category_id)

    def update_category(self, category_vo):
        db.session.merge(category_vo)
        db.session.commit()

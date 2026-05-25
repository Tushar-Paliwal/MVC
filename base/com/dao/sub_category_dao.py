from base import db
from base.com.vo.sub_category_vo import SubCategoryVo
from base.com.vo.category_vo import CategoryVo


class SubCategoryDao:
    def insert(self, sub_category_vo):
        db.session.add(sub_category_vo)
        db.session.commit()

    def view(self):
        sub_category_list = db.session.query(SubCategoryVo,CategoryVo).join(CategoryVo,
                            SubCategoryVo.subcategory_category_id==CategoryVo.category_id).all()
        return sub_category_list

    def delete(self, subcategory_id):
        subcategory_vo = SubCategoryVo.query.get(subcategory_id)
        db.session.delete(subcategory_vo)
        db.session.commit()

    # def get_subcategory_by_id(self, subcategory_id):
    #     subcategory_list =  SubCategoryVo.query.filter_by(subcategory_id=subcategory_id).all()
    #     return subcategory_list
    def get_subcategory_by_id(self, subcategory_id):
        return SubCategoryVo.query.get(subcategory_id)

    def update(self, subcategory_vo):
        db.session.merge(subcategory_vo)
        db.session.commit()

    def load_sub_category(self, category_id):
        sub_category_list = SubCategoryVo.query.filter_by(subcategory_category_id=category_id).all()
        return sub_category_list
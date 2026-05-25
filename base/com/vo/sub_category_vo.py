from base import db

class SubCategoryVo(db.Model):
    __tablename__ = 'subcategory_table'
    subcategory_id = db.Column('subcategory_id',db.Integer,primary_key=True,autoincrement=True)
    subcategory_name = db.Column('subcategory_name',db.String(50),nullable=False)
    subcategory_description = db.Column('subcategory_description',db.Text,nullable=False)

    subcategory_category_id = db.Column('category_id',db.Integer,db.ForeignKey('category_table.category_id',
                                        ondelete='CASCADE',onupdate='CASCADE'),nullable=False)

    def as_dict(self):
        return {
            'subcategory_id':self.subcategory_id,
            'subcategory_name':self.subcategory_name,
            'subcategory_description':self.subcategory_description,
        }
db.create_all()
from flask import *
from base import app
from base.com.dao.category_dao import CategoryDao
from base.com.dao.sub_category_dao import SubCategoryDao
from base.com.vo.sub_category_vo import SubCategoryVo

@app.route('/loadSubCategory')
def loadSubCategory():
    category_dao = CategoryDao()
    category_list = category_dao.view()
    return render_template('addSubCategory.html', category_list=category_list)


@app.route('/insertSubCategory', methods=['POST'])
def insertSubCategory():
    subcategory_vo = SubCategoryVo()
    subcategory_vo.subcategory_name = request.form.get('subcategory_name')
    subcategory_vo.subcategory_description = request.form.get('subcategory_description')
    subcategory_vo.subcategory_category_id = request.form.get('category_id')

    subcategory_dao = SubCategoryDao()
    subcategory_dao.insert(subcategory_vo)

    return redirect('/viewSubCategory')

@app.route('/viewSubCategory', methods=['GET'])
def viewSubCategory():
    subcategory_dao = SubCategoryDao()
    # category_dao = CategoryDao()
    # category_list = category_dao.view()
    subcategory_list = subcategory_dao.view()
    return render_template('viewSubCategory.html', subcategory_list=subcategory_list)


@app.route('/deleteSubCategory')
def deleteSubCategory():
    subcategory_dao = SubCategoryDao()
    subcategory_id = request.args.get('subcategory_id')
    subcategory_dao.delete(subcategory_id)
    return redirect('/viewSubCategory')

# @app.route('/edit_sub_category')
# def edit_sub_category():
#     subcategory_id = request.args.get('subcategory_id')
#     subcategory_dao = SubCategoryDao()
#     subcategory__vo = SubCategoryVo()
#     subcategory_vo = subcategory_dao.get_subcategory_by_id(subcategory_id)
#     category_dao = CategoryDao()
#     category_list = category_dao.get_category_by_id(subcategory__vo.subcategory_category_id)
#     return render_template('editSubCategory.html',subcategory=subcategory_vo,category_list=category_list)
@app.route('/editSubCategory')
def editSubCategory():
    subcategory_id = request.args.get('subcategory_id')

    subcategory_dao = SubCategoryDao()
    subcategory_vo = subcategory_dao.get_subcategory_by_id(subcategory_id)

    category_dao = CategoryDao()
    category_list = category_dao.view()

    return render_template(
        'editSubCategory.html',
        subcategory=subcategory_vo,
        category_list=category_list
    )

@app.route("/updateSubCategory", methods=["POST"])
def updateSubCategory():
    subcategory_id = request.form.get("subcategory_id")
    subcategory_name = request.form.get("subcategory_name")
    subcategory_description = request.form.get("subcategory_description")
    category_id = request.form.get("category_id")

    subcategory_dao = SubCategoryDao()
    subcategory_vo = subcategory_dao.get_subcategory_by_id(subcategory_id)

    subcategory_vo.subcategory_name = subcategory_name
    subcategory_vo.subcategory_description = subcategory_description
    subcategory_vo.subcategory_category_id = category_id

    subcategory_dao.update(subcategory_vo)
    return redirect("/viewSubCategory")





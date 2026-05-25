from flask import *
from base import app
from base.com.vo.category_vo import CategoryVo
from base.com.dao.category_dao import CategoryDao


# @app.route('/load')
# def load():
#     category_dao = CategoryDao()
#     category_dao_list = category_dao.view()
#     return ('addSubCategory.html',category_dao_list)
@app.route('/loadCategory')
def loadCategory():
    return render_template('addCategory.html')


@app.route('/addCategory', methods=['POST'])
def addCategory():
    category_vo = CategoryVo()
    category_vo.category_name = request.form.get('category_name')
    category_vo.category_description = request.form.get('category_description')

    category_dao = CategoryDao()
    category_dao.insert(category_vo)

    return redirect('/viewCategory')


@app.route('/viewCategory')
def viewCategory():
    category_dao = CategoryDao()
    category_list = category_dao.view()
    return render_template('viewCategory.html', category_list=category_list)


@app.route('/deleteCategory')
def deleteCategory():
    category_dao = CategoryDao()
    category_id = request.args.get('category_id')
    category_dao.delete(category_id)
    return redirect('/viewCategory')


# Edit
@app.route('/editCategory')
def editCategory():
    category_id = request.args.get('category_id')
    category_dao = CategoryDao()
    category_vo = category_dao.get_category_by_id(category_id)
    return render_template('editCategory.html', category=category_vo)


# Update
@app.route('/updateCategory', methods=['POST'])
def updateCategory():
    category_id = request.form.get('category_id')
    category_name = request.form.get('category_name')
    category_description = request.form.get('category_description')

    category_vo = CategoryVo()
    category_vo.category_id = category_id
    category_vo.category_name = category_name
    category_vo.category_description = category_description

    category_dao = CategoryDao()
    category_dao.update_category(category_vo)

    return redirect('/viewCategory')

# @app.route('/Sub_category')
# def sub_category():
#     category_vo = CategoryVo()
#     category_vo.category_id = request.form.get('category_id')
#     category_vo.category_name = request.form.get('category_name')
#     category_vo.category_description = request.form.get('category_description')
#
#     sub_category_vo = CategoryVo()


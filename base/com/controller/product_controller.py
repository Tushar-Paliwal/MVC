from flask import *
from base.com.dao.category_dao import CategoryDao
from base import app
from base.com.dao.product_dao import ProductDao
from base.com.vo.product_vo import ProductVo
from base.com.dao.sub_category_dao import SubCategoryDao
import os
from werkzeug.utils import secure_filename

PRODUCT_FOLDER = 'base/static/product/'
app.config["UPLOAD_FOLDER"] = PRODUCT_FOLDER


@app.route('/')
def product_index():
    return render_template('home.html')


@app.route('/load_category')
def load_category():
    category_dao = CategoryDao()
    category_list = category_dao.view()
    return render_template('addProduct.html', category_list=category_list)

@app.route('/load_subcategory')
def load_subcategory():
    category_id = request.args.get("category_id")
    sub_category_dao = SubCategoryDao()
    sub_category_list = sub_category_dao.load_sub_category(category_id)

    response_message = [i.as_dict() for i in sub_category_list]

    return jsonify(response_message)

@app.route('/addProduct', methods=['POST'])
def addProduct():
    product_name = request.form.get("product_name")
    product_description = request.form.get("product_description")
    product_price = request.form.get("product_price")
    product_quantity = request.form.get("product_quantity")


    image = request.files.get("product_image")
    image_name = secure_filename(image.filename)
    image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_name)
    image.save(image_path)

    product_dao = ProductDao()
    product_vo = ProductVo()

    product_vo.product_name = product_name
    product_vo.product_description = product_description
    product_vo.product_price = float(product_price)
    product_vo.product_quantity = int(product_quantity)
    product_vo.product_imagepath = image_path.replace("base","..")
    product_vo.product_image = image_name
    product_vo.product_subcategory_id = request.form.get("subcategory_id")
    product_vo.product_category_id = request.form.get("category_id")
    product_dao.insert_product(product_vo)

    return redirect(url_for('viewProduct'))


@app.route('/viewProduct')
def viewProduct():
    product_dao = ProductDao()
    product_list = product_dao.view_product()
    print(product_list)
    return render_template('viewProduct.html', product_list=product_list)

@app.route('/deleteProduct')
def deleteProduct():
    product_dao = ProductDao()
    product_id = request.args.get("product_id")
    product_dao.delete_product(product_id)
    return redirect(url_for('viewProduct'))

@app.route('/editProduct')
def editProduct():
    product_id = request.args.get("product_id")

    product_dao = ProductDao()
    product_vo = product_dao.get_product_by_id(product_id)

    category_dao = CategoryDao()
    category_list = category_dao.view()

    return render_template('editProduct.html', product_vo=product_vo, category_list=category_list)


@app.route('/get_subcategories')
def get_subcategories():
    category_id = request.args.get("category_id")

    sub_category_dao = SubCategoryDao()
    sub_category_list = sub_category_dao.load_sub_category(category_id)

    subCategories = [sc.as_dict() for sc in sub_category_list]
    return jsonify(subCategories)

    # return jsonify([subCategories.as_dict() for subCategories in sub_category_list])

@app.route('/updateProduct', methods=['POST'])
def updateProduct():
    product_id = request.form.get("product_id")
    product_dao = ProductDao()
    product_vo = product_dao.get_product_by_id(product_id)

    product_vo.product_name = request.form.get("product_name")
    product_vo.product_description = request.form.get("product_description")
    product_vo.product_price = float(request.form.get("product_price"))
    product_vo.product_quantity = int(request.form.get("product_quantity"))
    product_vo.product_category_id = request.form.get("category_id")
    product_vo.product_subcategory_id = request.form.get("subcategory_id")

    # image = request.files.get("product_image")
    # if image and image.filename != '':
    #     image_name = secure_filename(image.filename)
    #     image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_name)
    #     image.save(image_path)
    #     product_vo.product_image = image_name
    #     product_vo.product_imagepath = image_path.replace("base", "..")

    product_dao.update_product(product_vo)

    return redirect(url_for('viewProduct'))


@app.route('/productImage',methods=['GET','POST'])
def productImage():
    product_id = request.args.get("product_id")
    action = request.args.get("action")
    product_dao = ProductDao()
    product_vo = product_dao.get_product_by_id(product_id)

    if action == "delete":
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], product_vo.product_image)
        if os.path.exists(image_path):
            os.remove(image_path)
            flash('Product image deleted')
        else:
            flash('Product image not found')
        product_vo.product_image = None
        product_dao.update_product(product_vo)
        return redirect(url_for('viewProduct'))

    elif action == "edit":
        return render_template('editProductImage.html',product_vo=product_vo)

    elif action == "update":
        image = request.files.get("product_image")
        image_name = secure_filename(image.filename)
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_name)
        image.save(image_path)
        product_vo.product_image = image_name
        product_dao.update_product(product_vo)
        return redirect(url_for('viewProduct'))



    return redirect(url_for('viewProduct'))

















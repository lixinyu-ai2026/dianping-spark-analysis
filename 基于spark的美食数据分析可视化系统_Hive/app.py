import os.path
import re

from flask import Flask, render_template, request, redirect, url_for, session,jsonify
from  utils import hive,index_data,food_data_preview,type_chart_data,price_ana_data,rate_ana_data,area_chart_data,word_cloud_data,predict_data
from predict.index import *
app = Flask(__name__)
app.secret_key = ""

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    else:
        return_dict = {'code': '200', 'msg': '处理成功', 'result': False}
        cnt = hive.query("select count(1) from tbl_user where user_name = %s and password = %s",
                       [request.form['userName'], request.form['password']], 'select')
        if cnt[0][0]:
            session['userName'] = request.form['userName']
            return jsonify(return_dict)
        else:
            return_dict['code'] = '400'
            return_dict['msg'] = '用户名和密码不一致'
        return jsonify(return_dict)

@app.route('/logout')
def logout():
    session.clear()
    return redirect("/login")


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    else:
        return_dict = {'code': '200', 'msg': '处理成功', 'result': False}
        if request.form['password'] != request.form['checkPassword']:
            return_dict['code'] = '400'
            return_dict['msg'] = '密码和确认密码不一致'
        else:
            cnt = hive.query("select count(1) from tbl_user where user_name = %s", [request.form['userName']], 'select')
            if cnt[0][0]:
                return_dict['code'] = '400'
                return_dict['msg'] = '该用户名已被注册'
            else:
                hive.query("insert into tbl_user(user_name,password) values(%s,%s)",
                         [request.form['userName'],request.form['password']])
        return jsonify(return_dict)


@app.before_request
def before_request():
    path = re.compile(r'^/static')
    if re.search(path, request.path):
        return
    if request.path == '/login':
        return
    if request.path == '/register':
        return
    userName = session.get('userName')
    if userName :
        return None
    else:
        return redirect('/login')

@app.route('/index', methods=['GET', 'POST'])
def index():
    userName = session.get('userName')
    max_value, max_name,max_comment, most_type_name = index_data.get_index_data()
    x_data, y_data_1, y_data_2,type_pie_data, city_avg_data,cities = index_data.get_index_chart_data()
    return render_template('index.html',userName=userName,
                           max_value=max_value,
                           max_name=max_name,
                           max_comment=max_comment,
                           most_type_name=most_type_name,
                           x_data=x_data,
                           y_data_1=y_data_1,
                           y_data_2=y_data_2,
                           type_pie_data=type_pie_data,
                           city_avg_data=city_avg_data,
                           cities=cities)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    userName = session.get('userName')
    if request.method == 'GET':
        return render_template('profile.html',userName=userName)
    else:
        return_dict = {'code': '200', 'msg': '处理成功', 'result': False}
        if request.form['newPassword'] != request.form['checkNewPassword']:
            return_dict['code'] = '400'
            return_dict['msg'] = '新密码和确认密码不一致'
        else:
            cnt = hive.query("select count(1) from tbl_user where user_name = %s and password = %s",
                       [request.form['userName'], request.form['oldPassword']], 'select')
            if cnt[0][0]:
                session['userName'] = request.form['userName']
                hive.query("update tbl_user set password = %s where user_name = %s",
                         [request.form['newPassword'], request.form['userName']])
                return jsonify(return_dict)
            else:
                return_dict['code'] = '400'
                return_dict['msg'] = '原密码输入错误'
        return jsonify(return_dict)

@app.route('/data_preview', methods=['GET', 'POST'])
def data_preview():
    userName = session.get('userName')
    if request.method == 'GET':
        tableData = food_data_preview.get_data_preview(None)
        return render_template('data_preview.html',userName=userName,tableData=tableData[:20])
    else:
        tableData = food_data_preview.get_data_preview(request.form['title'])
        return render_template('data_preview.html', userName=userName, tableData=tableData[:20])

@app.route('/type_ana', methods=['GET', 'POST'])
def type_ana():
    userName = session.get('userName')
    line_x_data,line_y1_data,line_y2_data,line_y3_data,pie_specific_type_data,bar_x_data,bar_y_data = type_chart_data.get_type_chart_data()
    return render_template('type_ana.html',
                           userName=userName,
                           line_x_data=line_x_data,
                           line_y1_data=line_y1_data,
                           line_y2_data=line_y2_data,
                           line_y3_data=line_y3_data,
                           pie_specific_type_data=pie_specific_type_data,
                           bar_x_data=bar_x_data,
                           bar_y_data=bar_y_data)

@app.route('/price_ana', methods=['GET', 'POST'])
def price_ana():
    userName = session.get('userName')
    left_x_data, left_y_data, right_x_data, right_y_data, category_price_data = price_ana_data.get_price_data()
    return render_template('price_ana.html',
                           userName=userName,
                           left_x_data=left_x_data,
                           left_y_data=left_y_data,
                           right_x_data=right_x_data,
                           right_y_data=right_y_data,
                           category_price_data=category_price_data)


@app.route('/comment_ana', methods=['GET', 'POST'])
def comment_ana():
    userName = session.get('userName')
    start_count_data, x_data, y_data = rate_ana_data.get_rate_ana_data()
    return render_template('comment_ana.html',
                           userName=userName,
                           start_count_data=start_count_data,
                           x_data=x_data,
                           y_data=y_data)

@app.route('/area_ana', methods=['GET', 'POST'])
def area_ana():
    userName = session.get('userName')
    query_type = '最大值'
    if request.method == 'POST':
        query_type = request.form['query_type']
    map_data,x_data,y_data = area_chart_data.get_area_mam_data(query_type)
    return render_template('area_ana.html',
                           userName=userName,
                           map_data=map_data,
                           query_type=query_type,
                           x_data=x_data,
                           y_data=y_data)

@app.route('/word_cloud', methods=['GET', 'POST'])
def word_cloud():
    userName = session.get('userName')
    if not os.path.exists('static/img/title_word_cloud.png'):
         word_cloud_data.get_title_word_cloud_data()
    return render_template('word_cloud.html',
                           userName=userName,
                           img_src='/static/img/title_word_cloud.png')

@app.route('/predict_ana', methods=['GET', 'POST'])
def predict_ana():
    userName = session.get('userName')
    type_list = predict_data.get_food_data_type()
    if request.method == 'POST':
        predicted_value = predict_start({
            'avgPrice': request.form['avgPriece'],
            'type': request.form['type'],
            'tasterate': request.form['tasterate'],
            'envsrate': request.form['envsrate'],
            'serverate': request.form['serverate']
        })
        predicted_value = int(predicted_value / 10)
        return render_template('predict_ana.html',
                               userName=userName,
                               type_list=type_list,
                               predicted_value=predicted_value)

    else:
        return render_template('predict_ana.html',
                           userName=userName,
                           type_list=type_list)

if __name__ == '__main__':
    app.run(debug=True)

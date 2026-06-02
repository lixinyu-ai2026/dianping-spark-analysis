from pyhive import hive

conn = hive.Connection(host='hadoop101',port=10000,username='')
cursor = conn.cursor()


def query(sql,params,type='no_select'):
    params = tuple(params)
    cursor.execute(sql,params)
    if type != 'no_select':
        data_list = cursor.fetchall()
        conn.commit()
        return data_list
    else:
        conn.commit()
        return 'Hive数据库语句执行成功'


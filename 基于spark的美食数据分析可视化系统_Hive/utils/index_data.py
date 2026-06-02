from collections import defaultdict

from utils import public_data_hive


def get_index_data():
    food_data_list = list(public_data_hive.get_food_data())

    # 最高价格 最贵店铺
    max_value = 0
    max_name = ''
    for food_data in food_data_list:
        value = food_data[7]
        name = food_data[1]
        if value > max_value:
            max_value = value
            max_name = name

    # 最多评论
    max_comment = max(food_data[5] for food_data in food_data_list)

    #最多类型
    type_name_count = defaultdict(int)
    for food_data in food_data_list:
        type_name = food_data[2]
        type_name_count[type_name] += 1
    most_type_name = max(type_name_count, key=type_name_count.get)

    return max_value, max_name,max_comment, most_type_name

def get_index_chart_data():
    max_top_price = list(public_data_hive.get_max_top_price())
    x_data = [item[0] for item in max_top_price]
    y_data_1 = [item[1] for item in max_top_price]
    y_data_2 = [item[2] for item in max_top_price]

    type_count_list = list(public_data_hive.get_total_type_count())
    type_pie_data = []
    for type_count in type_count_list:
        type_pie_data.append({
            'name': type_count[0],
            'value': type_count[1],
        })
    city_avg_list = list(public_data_hive.get_city_avg())
    colorList = ['#FDD56A','#FDB36A','pink','#73ACFF','#FD866A']
    cities = []
    city_avg_data = []
    for index,city_avg in enumerate(city_avg_list):
        cities.append(city_avg[0])
        city_avg_data.append({
            'name': city_avg[0],
            'value': round(city_avg[1],0),
            'itemStyle': {'color': colorList[index % 5]}
        })

    return x_data, y_data_1, y_data_2,type_pie_data, city_avg_data,cities







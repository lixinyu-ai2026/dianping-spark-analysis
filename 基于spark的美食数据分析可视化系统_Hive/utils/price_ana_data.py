from utils import public_data_hive


def get_price_data():
    price_city_list = list(public_data_hive.get_max_price_city())
    category_price_list = list(public_data_hive.get_category_price())
    type_avg_price_list = list(public_data_hive.get_type_price())

    left_x_data = [price_city[0] for price_city in price_city_list]
    left_y_data = [price_city[1] for price_city in price_city_list]

    right_x_data = [type_avg_price[0] for type_avg_price in type_avg_price_list]
    right_y_data = [round(type_avg_price[1],1) for type_avg_price in type_avg_price_list]

    category_price_data = []
    for category_price in category_price_list:
        category_price_data.append({
            'name': category_price[0],
            'value': category_price[1]
        })

    return left_x_data, left_y_data, right_x_data, right_y_data, category_price_data

from utils import public_data_hive


def get_area_mam_data(query_type):
    max_avg_min_city_list = list(public_data_hive.get_max_avg_min_city())
    map_data = []
    if query_type == '最大值':
        for max_avg_min_city in max_avg_min_city_list:
            map_data.append({
                'name': max_avg_min_city[0],
                'value': max_avg_min_city[1],
            })
    elif query_type == '平均值':
        for max_avg_min_city in max_avg_min_city_list:
            map_data.append({
                'name': max_avg_min_city[0],
                'value': max_avg_min_city[2],
            })
    elif query_type == '最小值':
        for max_avg_min_city in max_avg_min_city_list:
            map_data.append({
                'name': max_avg_min_city[0],
                'value': max_avg_min_city[3],
            })

    address_hot_list = list(public_data_hive.get_hot_address())
    x_data = [address_hot[0] for address_hot in address_hot_list]
    y_data = [address_hot[1] for address_hot in address_hot_list]
    return map_data,x_data,y_data

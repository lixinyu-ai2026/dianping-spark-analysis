from utils import public_data_hive


def get_type_chart_data():
    type_rate_list = list(public_data_hive.get_type_rate())
    specific_type_list = list(public_data_hive.get_specific_type())
    type_comment_list = list(public_data_hive.get_type_comment())
    line_x_data = [type_rate[0] for type_rate in type_rate_list]
    line_y1_data = [round(type_rate[1],1) for type_rate in type_rate_list]
    line_y2_data = [round(type_rate[2],1) for type_rate in type_rate_list]
    line_y3_data = [round(type_rate[3],1) for type_rate in type_rate_list]

    pie_specific_type_data = []
    for specific_type in specific_type_list:
        pie_specific_type_data.append({
            'name': specific_type[0],
            'value': specific_type[1]
        })

    bar_x_data = [type_comment[0] for type_comment in type_comment_list]
    bar_y_data = [round(type_comment[1],1) for type_comment in type_comment_list]

    return line_x_data,line_y1_data,line_y2_data,line_y3_data,pie_specific_type_data,bar_x_data,bar_y_data
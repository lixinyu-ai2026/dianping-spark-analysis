from utils import public_data_hive


def get_rate_ana_data():
    start_count_list = list(public_data_hive.get_start_count())
    mix_rate_avg_list = list(public_data_hive.get_mix_rate_avg())

    start_count_data = []

    for start_count in start_count_list:
        start_count_data.append({
            'name': start_count[0] / 10,
            'value': start_count[1]
        })



    x_data = [mix_rate[0] for mix_rate in mix_rate_avg_list]
    y_data = [round(mix_rate[1],1) for mix_rate in mix_rate_avg_list]

    return start_count_data, x_data, y_data
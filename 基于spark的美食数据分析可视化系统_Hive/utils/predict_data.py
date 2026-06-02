from utils import public_data_hive

def get_food_data_type():
    food_data_list = list(public_data_hive.get_food_data())
    type_list = list(set([food_data[2] for food_data in food_data_list]))
    return type_list
from utils import hive


def get_food_data():
    food_data = hive.query('select * from food_data',[],'select')
    return food_data

def get_max_top_price():
    max_top_price = hive.query('select * from max_top_price',[],'select')
    return max_top_price

def get_total_type_count():
    total_type_count = hive.query('select * from total_type_count',[],'select')
    return total_type_count

def get_city_avg():
    city_avg = hive.query('select * from city_avg',[],'select')
    return city_avg

def get_type_comment():
    type_comment = hive.query('select * from type_comment',[],'select')
    return type_comment

def get_type_rate():
    type_rate = hive.query('select * from type_rate',[],'select')
    return type_rate

def get_specific_type():
    specific_type = hive.query('select * from specific_type',[],'select')
    return specific_type

def get_max_price_city():
    max_price_city = hive.query('select * from max_price_city',[],'select')
    return max_price_city

def get_category_price():
    category_price = hive.query('select * from category_price',[],'select')
    return category_price

def get_type_price():
    type_price = hive.query('select * from type_price',[],'select')
    return type_price

def get_start_count():
    start_count = hive.query('select * from start_count',[],'select')
    return start_count

def get_mix_rate_avg():
    mix_rate_avg = hive.query('select * from mix_rate_avg',[],'select')
    return mix_rate_avg

def get_max_avg_min_city():
    max_avg_min_city = hive.query('select * from max_avg_min_city',[],'select')
    return max_avg_min_city

def get_hot_address():
    hot_address = hive.query('select * from hot_address',[],'select')
    return hot_address







from utils import hive


def get_data_preview(title):
    # food_data = db.query("select * from food_data", [], 'select')
    if title is None:
        food_data = hive.query("select * from food_data", [], 'select')
    else:
        title_key_word = '%' + title + '%'
        food_data = hive.query("select * from food_data where title like %s", [title_key_word], 'select')
    return food_data

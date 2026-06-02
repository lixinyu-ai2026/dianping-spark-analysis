import pandas as pd

data_list = pd.read_csv('../data/dataList.csv')
detail_list = pd.read_csv('../data/detailList.csv')

merge_data = pd.merge(data_list,detail_list,on = 'detailLink' ,how = 'left')
merge_data.to_csv('../data/food_data.csv',index=False)
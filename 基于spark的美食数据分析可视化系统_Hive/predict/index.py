from tensorflow import keras
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder,MinMaxScaler

# 读取数据
data = pd.read_csv('predict/food_data.csv')

# 特征值和目标值
features = ['avgPrice','type','tasterate','envsrate','serverate']
target = 'start'

# 处理特征
label_encoder = LabelEncoder()
data['type'] = label_encoder.fit_transform(data['type'])

# 归一化处理
scaler_x = MinMaxScaler()
scaler_y = MinMaxScaler()

x = scaler_x.fit_transform(data[features])
y = scaler_y.fit_transform(data[[target]])

# 生成时间序列
time_steps = 5
x_sep = []
y_sep = []

for i in range(time_steps,len(x)):
    x_sep.append(x[i-time_steps:i])
    y_sep.append(y[i])

x_sep,y_sep = np.array(x_sep),np.array(y_sep)

# 创建LSTM模型
model = keras.Sequential([
    keras.layers.LSTM(50,return_sequences=True,input_shape=(x_sep.shape[1],x_sep.shape[2])),
    keras.layers.LSTM(50),
    keras.layers.Dense(1)
])

# 模型优化
model.compile(optimizer='adam',loss='mean_squared_error')
model.fit(x_sep,y_sep,epochs=50,batch_size=32)

def predict_start(single_data):
    single_data_df = pd.DataFrame([single_data])
    single_data_df['type'] = label_encoder.transform([single_data['type']])
    single_data_scaled = scaler_x.transform(single_data_df)

    new_data_sep = []
    for i in range(time_steps):
        new_data_sep.append(single_data_scaled[0])

    new_data_sep = np.array(new_data_sep)
    new_data_sep = np.reshape(new_data_sep,(1,time_steps,single_data_scaled.shape[1]))

    y_pred_scaled = model.predict(new_data_sep)
    y_pred = scaler_y.inverse_transform(y_pred_scaled)
    return y_pred[0,0]

# single_data_example = {
#     'avgPrice':20,
#     'type':'小吃快餐',
#     'tasterate':4.2,
#     'envsrate':3.6,
#     'serverate':4.0
# }


























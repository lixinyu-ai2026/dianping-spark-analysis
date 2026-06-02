from utils import public_data_hive
from array import array

import numpy as np
from PIL import Image
from wordcloud import WordCloud
from matplotlib import pyplot as plt

import jieba


def get_title_word_cloud_data():
    food_data_list = public_data_hive.get_food_data()

    text = ''
    for food_data in food_data_list:
        text += food_data[1]

    cut = jieba.cut(text)
    string = ' '.join(cut)
    img = Image.open('static/img/chinese.png')
    img_arr = np.array(img)

    wc = WordCloud(
        background_color="white",
        mask=img_arr,
        font_path="STKAITI.TTF"
    )
    wc.generate_from_text(string)

    flg = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')
    plt.savefig('static/img/title_word_cloud.png')

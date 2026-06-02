from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

import pandas as pd
import time
import os
import csv





def startBrowser():
    service = Service('./chromedriver.exe')
    options = webdriver.ChromeOptions()
    options.add_experimental_option("debuggerAddress","127.0.0.1:9222")
    proxy = {
        "http": "http://39.102.208.236:80"
    }
    options.add_argument('--proxy-server=%s' % proxy['http'])
    browser = webdriver.Chrome(service=service,options=options)
    return browser

def save_to_csv(resultData):
    with open('../data/detailList.csv', 'a', newline='',encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(resultData)

def spider_out(detail):
    browser = startBrowser()
    browser.get(detail)
    try:
        scoreText = browser.find_element(by=By.XPATH,value='//span[@class="scoreText wx-text"]').text
        scoreItem = scoreText.split(' ')
        # 口味
        tasterate = float(scoreItem[0].split(':')[1].strip())
        # 环境
        envsrate = float(scoreItem[1].split(':')[1].strip())
        # 服务
        serverate = float(scoreItem[2].split(':')[1].strip())
    except:
        tasterate = 0
        envsrate = 0
        serverate = 0

    time.sleep(10)
    save_to_csv([detail, tasterate, envsrate, serverate])


def init():
    if not os.path.exists('../data/detailList.csv'):
        with open('../data/detailList.csv', 'w', newline='',encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['detailLink','tasterate','envsrate','serverate'])

if __name__ == '__main__':
    init()
    df = pd.read_csv('../data/dataList.csv')
    detailLinks = df.iloc[:,9].tolist()

    for index,detailLink in enumerate(detailLinks):
        print('索引值:%s,详情url:%s' %(index,detailLink))
        spider_out(detailLink)


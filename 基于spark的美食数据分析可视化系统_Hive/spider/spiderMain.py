from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

import os
import csv
import time

def startBrowser():
    service = Service('./chromedriver.exe')
    options = webdriver.ChromeOptions()
    options.add_experimental_option("debuggerAddress","127.0.0.1:9222")
    browser = webdriver.Chrome(service=service,options=options)
    return browser

def save_to_csv(resultList):
    with open('../data/dataList.csv', 'a', newline='',encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        for rowData in resultList:
            writer.writerow(rowData)

def spiderArticleMain(url,city,typeV,typeK,pageStart,pageEnd):
    for page in range(pageStart,pageEnd):
        resultList = []
        browser = startBrowser()
        print('%s--->%s--->第%d页---->列表URL:' %(city,typeK,page),url.format(typeV,page))
        browser.get(url.format(typeV,page))
        time.sleep(2)
        lis = browser.find_elements(by=By.XPATH,value='//div[@id="shop-all-list"]/ul/li')
        try:
            for item in lis:
                try:
                    resultData = []
                    resultData.append(city)

                    title = item.find_element(by=By.XPATH,value='./div[@class="txt"]/div[@class="tit"]/a/h4').text
                    resultData.append(title)

                    type = item.find_element(by=By.XPATH,value='./div[@class="txt"]/div[@class="tag-addr"]/a[1]/span').text
                    resultData.append(type)

                    address = item.find_element(by=By.XPATH,value='./div[@class="txt"]/div[@class="tag-addr"]/a[2]/span').text
                    resultData.append(address)

                    cover = item.find_element(by=By.XPATH,value='./div[@class="pic"]/a/img').get_attribute('src')
                    resultData.append(cover)

                    totalComment = item.find_element(by=By.XPATH,value='./div[2]/div[2]/a[1]/b').text
                    resultData.append(totalComment)

                    start_class = item.find_element(by=By.XPATH,value='.//*[@class="star_icon"]/span[1]').get_attribute('class')
                    start = start_class.split(' ')[1].split('_')[-1]
                    resultData.append(start)

                    avgPrice = item.find_element(by=By.XPATH,value='./div[2]/div[2]/a[2]/b').text[1:]
                    resultData.append(avgPrice)

                    totalType = typeK
                    resultData.append(totalType)

                    detailLink = item.find_element(by=By.XPATH,value='./div[@class="pic"]/a').get_attribute('href')
                    resultData.append(detailLink)
                    resultList.append(resultData)
                except:
                    print('解析失败')
        except:
            print('error-->%s--->%s--->第%d页---->列表URL:' % (city, typeK, page), url.format(typeV, page))
            pass

        if len(resultList) > 0:
            save_to_csv(resultList)




def init():
    if not os.path.exists('../data/dataList.csv'):
        with open('../data/dataList.csv', 'w', newline='',encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['city','title','type','address','cover','totalComment','start','avgPrice','totalType','detailLink'])


if __name__ == '__main__':
    init()
    typeList = ['g112','g2714','g117','g508','g114','g102','g34303','g116','g104','g110']
    typeNameList = ['小吃快餐','水果生鲜','面包蛋糕甜品','烧烤烤串','韩国料理','川菜','烤肉','西餐','湘菜','火锅']
    # typeList = [  'g104', 'g110']
    # typeNameList = ['湘菜','火锅']
    typeDict = dict(zip(typeNameList, typeList))

    cityDict = {
        # "guangzhou": "广州",
        # "wuhan": "武汉",
        # "chongqing": "重庆",
        # "beijing": "北京",
        "shanghai": "上海",

        # "tianjin": "天津",
        # "haerbin": "哈尔滨",
        # "changchun": "长春",
        # "shenyang": "沈阳",
        # "nanjing": "南京",
        # "hangzhou": "杭州",
        # "hefei": "合肥",
        # "fuzhou": "福州",
        # "nanchang": "南昌",
        # "shijiazhuang": "石家庄",
        # "zhengzhou": "郑州",
        #
        # "changsha": "长沙",
        # "guangzhou": "广州",
        # "nanning": "南宁",
        # "haikou": "海口",
        # "chengdu": "成都",
        # "guiyang": "贵阳",
        # "kunming": "昆明",
        # "lhasa": "拉萨",
        # "xian": "西安",
        # "lanzhou": "兰州",
        # "xining": "西宁",
        # "yinchuan": "银川",
        # "urumqi": "乌鲁木齐",
        # "hohhot": "呼和浩特",
        # "sanya": "三亚",
        # "shenzhen": "深圳"
    }


    for cityK,cityV in cityDict.items():
        url = 'https://www.dianping.com/'+cityK+'/ch10/{0}p{1}'
        city = cityV
        for k,v in typeDict.items():
            spiderArticleMain(url,city,v,k,1,10)































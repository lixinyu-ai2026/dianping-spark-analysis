import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import csv
import random
import re

# 动态请求头
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0'
]
# 设置请求头
headers = {
    'User-Agent': random.choice(user_agents),
    'Referer': 'https://www.dianping.com/',
    'Cookie': 'navCtgScroll=0; _lxsdk_cuid=1820ba0da15c8-034b2b5d70fac7-74492f2a-1bcab9-1820ba0da15c8; _lxsdk=1820ba0da15c8-034b2b5d70fac7-74492f2a-1bcab9-1820ba0da15c8; _hc.v=ee5d34fe-5918-eaa4-504a-5e44b3b3643c.1748417613; s_ViewType=10; WEBDFPID=2u975zz6999y5066zy67yz7w1v37551x80284w7u1z997958u78vvu17-1748504237197-1748417836456IECKCWMfd79fef3d01d5e9aadc18ccd4d0c95074742; qruuid=8f177bf9-32a5-4872-9f66-ac523a612088; dplet=9fca3c764cc93e4b5961229d48dee0f8; dper=0202fe21a51a5df74ea6f21426b1bc301df429fc1e14a5c3674a9487b4e1704a5d9a32d97064d1f3d2c151afd65f5b2222c6ff21fe4f08eb9a1f000000006f290000681e7beb68612124248d703f1a2db295e2a3c2efde30a121cf308ce85a5606ad1601c0f2772d8ccd449ca352e1cf3d0f; ll=7fd06e815b796be3df069dec7836c3df; ua=Tlomlzp; ctu=585cc59c77feff311b79d61db61830819b2ce216bebaad603858ce2edffe9b52; Hm_lvt_602b80cf8079ae6591966cc70a3940e7=1748417876; HMACCOUNT=9A0800C7E8752AA5; fspop=test; logan_session_token=g5fgvoy8iz9z75pd5atg; Hm_lpvt_602b80cf8079ae6591966cc70a3940e7=1748418117; _lxsdk_s=19715cf8e59-f24-5d4-98d%7C%7C295'  # 定期更新Cookie
}


# 目标URL和数据存储初始化
base_url = 'https://www.dianping.com/shanghai/ch10/o1p{}'
all_data = []

# 循环爬取1-20页
for page in range(1, 20):
    # 构建当前页面URL
    url = base_url.format(page)
    # 发送请求（添加超时和重试机制）
    try:
        response = requests.get(url, 
                              headers=headers,
                              timeout=10,
                              verify=False)  
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"第{page}页请求失败: {e}")
        continue  # 跳过当前页，继续下一页
    
    response.encoding = 'utf-8'
    
    # 解析HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 提取店铺信息
    shop_list = soup.select('#shop-all-list ul li')
    if not shop_list:
        print(f"第{page}页未找到店铺信息，可能页面结构已更改")
        continue  # 跳过当前页，继续下一页
    
    # 存储当前页数据的列表
    data = []
    
    for shop in shop_list:
        try:
            item = {}
            
            # 店铺名称
            item['店铺名称'] = shop.select_one('.tit h4').text.strip() if shop.select_one('.tit h4') else ''
            
            # 评分
            stars = shop.select('.star_icon .star_50')  # 匹配 5 星
            if not stars:
                stars = shop.select('.star_icon .star_45')  # 匹配 4.5 星
                if stars:
                    item['评分'] = 4.5
                else:
                    stars = shop.select('.star_icon .star_40')  # 匹配 4 星
                    if stars:
                        item['评分'] = 4
                    else:
                        stars = shop.select('.star_icon .star_35')  # 匹配 3.5 星
                        if stars:
                            item['评分'] = 3.5
                        else:
                            stars = shop.select('.star_icon .star_30')  # 匹配 3 星
                            if stars:
                                item['评分'] = 3
                            else:
                                stars = shop.select('.star_icon .star_25')  # 匹配 2.5 星
            else:
                item['评分'] = 5  # 完全匹配 5 星
            
            # 评论数
            review = shop.select_one('.review-num b')
            item['评论数'] = int(review.text.strip()) if review and review.text.strip().isdigit() else 0
            
            # 人均价格
            price = shop.select_one('.mean-price b')
            item['人均消费'] = price.text.strip() if price else '未知'
            
            # 推荐菜
            recommend_dishes = [a.text for a in shop.select('.recommend a')]
            item['推荐菜'] = '，'.join(recommend_dishes) if recommend_dishes else '无'
            
            # 分类和地址
            tags = [tag.text for tag in shop.select('.tag-addr .tag')]
            item['类别'] = tags[0] if len(tags) > 0 else '未知'
            item['地址'] = tags[1] if len(tags) > 1 else '未知'
            
            data.append(item)
            time.sleep(1) # 更安全的间隔
        except Exception as e:
            print(f"解析第{page}页店铺错误: {e}")
            continue
    
    # 将当前页数据添加到所有数据列表
    all_data.extend(data)
    
    print(f"第{page}页爬取完成，共获取{len(data)}条数据")
    
    # 适当延时，避免被封禁
    time.sleep(2) 


# 转换为DataFrame
df = pd.DataFrame(all_data)
# 显示数据
print(f"总共爬取到 {len(df)} 条数据")
print(df.head())

# 保存到CSV
try:
    df.to_csv('大众点评美食.csv', 
             index=False, 
             encoding='utf_8_sig',  
             errors='ignore')  
    print("数据已保存到 大众点评美食.csv")
except Exception as e:
    print(f"保存文件失败: {e}")
# 基于 Spark + Hive 的大众点评美食大数据分析与可视化系统

面向大众点评餐饮数据的**采集 → 离线分析 → Web 可视化 → 评分预测**完整链路实践项目，适用于大数据开发 / 数据分析方向学习与展示。

## 项目简介

本项目以大众点评店铺数据为研究对象，完成以下能力：

1. **数据采集**：Selenium 自动化爬取店铺列表与详情，导出 CSV
2. **数据仓库**：PySpark 清洗入库 Hive（HDFS + Parquet）
3. **离线分析**：Spark SQL 多维度聚合（价格、品类、城市、评价等）
4. **可视化平台**：Flask + ECharts 交互式分析看板
5. **评分预测**：基于 LSTM 的店铺星级预测

另含 `大众点评数据分析` 模块：Scala Spark 在 HDFS 上的 TOP20、词频等统计分析脚本。

## 技术栈

| 类别 | 技术 |
|------|------|
| 数据采集 | Python、Selenium、Requests、BeautifulSoup |
| 大数据 | Apache Spark 3.x、Apache Hive、HDFS |
| 数仓查询 | PyHive |
| Web 后端 | Flask |
| 可视化 | ECharts、Jinja2、jieba、WordCloud |
| 机器学习 | TensorFlow/Keras、scikit-learn、Pandas |
| 其他 | Jupyter、Scala Spark |

## 系统架构

```mermaid
flowchart LR
    A[大众点评] -->|Selenium/Requests| B[CSV 原始数据]
    B -->|spark_fir_hive.py| C[(Hive: food_data)]
    C -->|spark_ana_hive.py| D[(Hive 分析结果表)]
    D -->|PyHive| E[Flask Web]
    E --> F[ECharts 可视化]
    C --> G[LSTM 评分预测]
```

## 目录结构

```
期末大作业/
├── 基于spark的美食数据分析可视化系统_Hive/   # 主系统
│   ├── app.py                 # Flask 入口
│   ├── requirements.txt
│   ├── spider/                # 爬虫（Selenium / Requests）
│   ├── spark/
│   │   ├── spark_fir_hive.py  # CSV → Hive 入库
│   │   └── spark_ana_hive.py  # Spark SQL 聚合分析
│   ├── utils/                 # Hive 查询与图表数据封装
│   ├── predict/               # LSTM 预测模块
│   ├── templates/             # 前端页面
│   ├── static/                # 静态资源
│   ├── data/                  # 样例 CSV 数据
│   └── db/                    # Hive 用户表 DDL
└── 大众点评数据分析/              # 补充分析
    ├── spider/                # Jupyter 爬虫
    └── code/                  # Scala Spark 分析脚本
```

## 功能模块

### Web 分析看板（`基于spark的美食数据分析可视化系统_Hive`）

| 页面 | 说明 |
|------|------|
| 首页 | 核心指标概览、价格 TOP、品类分布、城市均价 |
| 数据总览 | 餐饮数据表格预览与检索 |
| 类型分析 | 品类评论、口味/环境/服务评分对比 |
| 价格分析 | 高价 TOP、品类均价、价格区间分布 |
| 评价分析 | 星级分布、类型评论量 |
| 地区分析 | 地图与柱状图（城市均价最大/最小/平均） |
| 词云图 | 店铺名称 jieba 分词词云 |
| 评价预测 | 输入人均、品类、三维评分，LSTM 预测星级 |

### Spark 离线分析（`spark_ana_hive.py`）

生成并写入 Hive 的部分结果表包括：

- `max_top_price` — 人均价格 TOP10  
- `total_type_count` / `specific_type` — 品类统计  
- `city_avg` / `max_avg_min_city` — 城市均价  
- `type_comment` / `type_rate` — 品类评论与服务评分  
- `category_price` — 价格区间分布  
- `start_count` — 星级分布  
- `hot_address` — 热门地址评论汇总  
- 等

## 环境要求

### 基础环境

- Python 3.8+
- JDK 8+
- Hadoop 3.x + HDFS
- Hive 3.x（HiveServer2，默认端口 10000）
- Apache Spark 3.2+（已配置 Hive 支持）
- Chrome 浏览器 + 与版本匹配的 ChromeDriver（Selenium 爬虫）

### Python 依赖

主系统依赖安装：

```bash
cd 基于spark的美食数据分析可视化系统_Hive
pip install -r requirements.txt
pip install tensorflow scikit-learn
```

> `predict` 模块使用 TensorFlow/Keras 与 scikit-learn，需额外安装。

## 配置说明

部署前请根据本机环境修改以下配置。

### 1. Hive 连接（`utils/hive.py`）

```python
conn = hive.Connection(host='你的Hive主机', port=10000, username='你的用户名')
```

### 2. Spark 与 HDFS（`spark/spark_fir_hive.py`、`spark/spark_ana_hive.py`）

- `spark.sql.warehouse.dir`：Hive 仓库在 HDFS 上的路径  
- `spark.jars`：MySQL/Hive 所需 JDBC 驱动路径  
- `spark_fir_hive.py` 中 CSV 的 `load(...)` 路径改为本机 `data/food_data.csv` 的绝对路径  

### 3. Flask 密钥（`app.py`）

生产环境请设置环境变量或修改 `app.secret_key`，勿使用空字符串提交到公开仓库。

### 4. 爬虫 Cookie（`spider/spiders.py`）

Requests 爬虫中的 `Cookie` 为个人会话信息，**请勿提交到 GitHub**。本地运行时自行在浏览器登录大众点评后更新 Cookie，或改用 Selenium 方案（`spiderMain.py`）。

## 快速开始

### 方式一：仅体验 Web 可视化（使用已有 CSV + Hive 数据）

前提：Hive 中已存在 `food_data` 及分析结果表（可先运行下方 Spark 脚本，或使用仓库内样例数据完成入库）。

```bash
cd 基于spark的美食数据分析可视化系统_Hive

# 1. 创建用户表（在 Hive 中执行）
#    参考 db/dazhongdianping.sql

# 2. 启动 Web
python app.py
```

浏览器访问：`http://127.0.0.1:5000`

默认测试账号（见 `db/dazhongdianping.sql`）：

| 用户名 | 密码 |
|--------|------|
| zhangsan | 123456 |

### 方式二：完整流水线

#### 步骤 1：数据采集（Selenium，可选）

```text
# 1. 以远程调试模式启动 Chrome
chrome.exe --remote-debugging-port=9222

# 2. 验证
http://localhost:9222/json

# 3. 运行列表页爬虫
cd spider
python spiderMain.py
```

详情页爬取、CSV 合并见 `spider/spiderDetail.py`、`spider/combine.py`。

#### 步骤 2：数据入库 Hive

```bash
# 将 data/food_data.csv 路径配置正确后执行
python spark/spark_fir_hive.py
```

#### 步骤 3：离线聚合分析

```bash
python spark/spark_ana_hive.py
```

#### 步骤 4：启动 Web 服务

```bash
python app.py
```

### 方式三：Scala Spark 分析（`大众点评数据分析`）

将 `data.csv` 上传至 HDFS `/input/data.csv` 后，在 Spark Shell 中运行：

```bash
spark-shell -i code/DianpingAnalysisForShell.scala
```

输出包括评分/评论/人均消费 TOP20 等，结果写入 HDFS `/output/`。

## 数据字段说明

`food_data` 主要字段：

| 字段 | 说明 |
|------|------|
| city | 城市 |
| title | 店铺名称 |
| type | 细分品类 |
| address | 地址 |
| totalComment | 评论数 |
| start | 星级（×10，如 40 表示 4.0 星） |
| avgPrice | 人均消费（元） |
| totalType | 大类（如小吃快餐） |
| tasterate / envsrate / serverate | 口味 / 环境 / 服务评分 |

## 注意事项

1. **合规使用**：大众点评数据仅供学习研究，请遵守网站 robots 协议与相关法律法规，控制爬取频率。  
2. **敏感信息**：上传 GitHub 前请检查 Cookie、数据库密码、`secret_key` 等是否已脱敏。  
3. **集群依赖**：完整功能依赖 Hadoop/Hive 集群；无集群时可仅保留 CSV + 部分 Flask 页面做演示（需自行改造数据层）。  
4. **预测模块**：首次进入「评价预测」会加载并训练 LSTM，耗时与机器性能相关。

## 常见问题

**Q: `pyhive` 连接 Hive 失败？**  
确认 HiveServer2 已启动，主机名/端口/防火墙配置正确，且本机可解析 `host`（如 `hadoop101` 需配置 hosts 或改为 IP）。

**Q: Spark 写入 Hive 报错？**  
检查 Spark 是否以 `--jars` 或 `spark.jars` 引入 Hive/Hadoop 依赖，以及 HDFS 权限与 warehouse 路径。

**Q: 词云图不显示？**  
确认已安装 `jieba`、`wordcloud`，并检查 `static/img/` 目录写入权限。

## 许可证

本项目仅供学习交流使用。数据版权归大众点评及原权利人所有。

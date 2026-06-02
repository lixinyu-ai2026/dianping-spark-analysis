from pyspark.sql import SparkSession
from pyspark.sql.functions import monotonically_increasing_id
from pyspark.sql.types import StructType, IntegerType, StringType,FloatType

if __name__ == "__main__":
    print('美食数据加载')
    #构建SparkSession
    spark = SparkSession.builder.master('local[*]').appName('sparkSQL')\
        .config('spark.sql.shuffle.partitions', 2)\
        .config('spark.sql.warehouse.dir', 'hdfs://hadoop101:8020/user/hive/warehouse')\
        .enableHiveSupport()\
        .config("spark.jars", "/opt/module/spark-3.2.0-bin-hadoop3.2/jars/mysql-connector-java-8.0.15.jar")\
        .getOrCreate()

    sc = spark.sparkContext

    # 读取外部数据

    #city,title,type,address,cover,totalComment,start,avgPrice,totalType,detailLink,tasterate,envsrate,serverate
    schema = StructType() \
            .add('city', StringType(),nullable=True) \
            .add('title', StringType(),nullable=True) \
            .add('type',StringType(),nullable=True)\
            .add('address',StringType(),nullable=True)\
            .add('cover',StringType(),nullable=True)\
            .add('totalComment',IntegerType(),nullable=True)\
            .add('start',IntegerType(),nullable=True)\
            .add('avgPrice',IntegerType(),nullable=True)\
            .add('totalType',StringType(),nullable=True)\
            .add('detailLink',StringType(),nullable=True)\
            .add('tasterate',FloatType(),nullable=True)\
            .add('envsrate',FloatType(),nullable=True)\
            .add('serverate',FloatType(),nullable=True)\

    df = spark.read.format('csv')\
        .option("header",True)\
        .option('sep',',')\
        .option('encoding','utf-8')\
        .schema(schema=schema)\
        .load("file:///opt/workspace/python_workspace/基于spark的美食数据分析可视化系统/data/food_data.csv")

    # 增加id值
    df = df.withColumn("id",monotonically_increasing_id())

    # 去重
    df.drop_duplicates()

    # 去除空值
    df.na.drop()

    df.show()

    #写入Hive数据库
    df.write.mode('overwrite').format('hive').saveAsTable('food_data','parquet')

    # 查询Hive中的数据
    spark.sql('select * from food_data').show()

    spark.stop()



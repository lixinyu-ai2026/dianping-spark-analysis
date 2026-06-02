from pyspark.sql import functions as F
from pyspark.sql import SparkSession
from pyspark.sql.functions import monotonically_increasing_id, col, avg, when,max,min,sum
from pyspark.sql.types import StructType, IntegerType, StringType,FloatType


if __name__ == "__main__":
    print('美食数据分析')
    #构建SparkSession
    spark = SparkSession.builder.master('local[*]').appName('sparkSQL')\
        .config('spark.sql.shuffle.partitions', 2)\
        .config('spark.sql.warehouse.dir', 'hdfs://hadoop101:8020/user/hive/warehouse')\
        .enableHiveSupport()\
        .config("spark.jars", "/opt/module/spark-3.2.0-bin-hadoop3.2/jars/mysql-connector-java-8.0.15.jar")\
        .getOrCreate()

    sc = spark.sparkContext

    # 读取数据
    food_data = spark.read.table('food_data')

    # 需求一 价格TOP10 评分
    top_ten_price = food_data.orderBy(food_data.avgPrice.desc()).limit(10)
    result = top_ten_price.select('title','start','avgPrice')
    result.write.mode('overwrite').format('hive').saveAsTable('max_top_price', 'parquet')

    # 需求二 类型统计
    result2 = food_data.groupby('totalType').count()
    result2.write.mode('overwrite').format('hive').saveAsTable('total_type_count', 'parquet')


    # 需求三 城市均价
    result3 = food_data.groupby('city').agg(F.avg('avgPrice').alias('averagePrice'))
    result3.write.mode('overwrite').format('hive').saveAsTable('city_avg', 'parquet')

    # 需求四 类型-评论分析
    result4 = food_data.groupby('totalType').agg(avg('totalComment').alias('commentAvg'))
    result4.write.mode('overwrite').format('hive').saveAsTable('type_comment', 'parquet')

    # 需求五 类型 服务等相关分析
    result5 = food_data.groupby('totalType').agg(
        avg('tasterate').alias('avgTasterate'),
        avg('envsrate').alias('avgEnvsrate'),
        avg('serverate').alias('avgServerate'))
    result5.write.mode('overwrite').format('hive').saveAsTable('type_rate', 'parquet')

    #需求六 精确类型
    result6 = food_data.groupby('type').count()
    result6.write.mode('overwrite').format('hive').saveAsTable('specific_type', 'parquet')

    # 需求七 精确类型
    result7 = food_data.groupby('city').agg(max('avgPrice').alias('maxAvgPrice'))
    result7.write.mode('overwrite').format('hive').saveAsTable('max_price_city', 'parquet')


    #需求八 价格分类
    food_with_category = food_data.withColumn('priceCategory',
                                              when(col('avgPrice').between(0,15),'0-15元')
                                              .when(col('avgPrice').between(15,50),'15-50元')
                                              .when(col('avgPrice').between(50,100),'50-100元')
                                              .when(col('avgPrice').between(100,200),'100-200元')
                                              .when(col('avgPrice').between(200,500),'200-500元')
                                              .otherwise('500元以上')
                                              )
    result8 = food_with_category.groupby('priceCategory').count()
    result8.write.mode('overwrite').format('hive').saveAsTable('category_price', 'parquet')

    # 需求九 类型均价
    result9 = food_data.groupby('totalType').agg(avg('avgPrice').alias('allAvgPrice'))
    result9.write.mode('overwrite').format('hive').saveAsTable('type_price', 'parquet')

    # 需求十 星级分布
    result10 = food_data.groupby('start').count()
    result10.write.mode('overwrite').format('hive').saveAsTable('start_count', 'parquet')

    # 需求十一 服务分布统计
    fooddata_with_mixrate = food_data.withColumn('mixrate',col('tasterate') + col('envsrate') + col('serverate'))
    result11 = fooddata_with_mixrate.groupby('city').agg(avg('mixrate').alias('avgMixRate'))
    result11.write.mode('overwrite').format('hive').saveAsTable('mix_rate_avg', 'parquet')

    #需求十二 城市 最大、最小、平均
    result12 = food_data.groupby('city').agg(
        max('avgPrice').alias('maxAvgPrice'),
        avg('avgPrice').alias('avgAvgPrice'),
        min('avgPrice').alias('minAvgPrice'),
    )
    result12.write.mode('overwrite').format('hive').saveAsTable('max_avg_min_city', 'parquet')

    # 需求十三 城市 最大、最小、平均
    result13 = food_data.groupby('address').agg(sum('totalComment').alias('sumTotalComment'))
    result13.write.mode('overwrite').format('hive').saveAsTable('hot_address', 'parquet')








































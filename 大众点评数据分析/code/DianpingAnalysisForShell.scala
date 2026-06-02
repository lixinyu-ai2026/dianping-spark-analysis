// 导入必要的隐式转换和函数
import spark.implicits._
import org.apache.spark.sql.functions._

// 设置文件路径
val inputPath = "hdfs:///input/data.csv"
val outputPath = "hdfs:///output"

try {
  // 读取CSV文件
  val df = spark.read
    .option("header", "true")
    .option("encoding", "UTF-8")
    .csv(inputPath)
  
  println("数据加载成功")
  
  // 预览数据
  println("=== 数据预览 ===")
  df.show(3, false)
  
  // 1. 评分TOP20
  println("=== 评分TOP20 ===")
  val topRatingDF = df
    .withColumn("评分值", col("评分").cast("double"))
    .select("店铺名称", "评分", "评论数", "人均消费", "类别", "地址")
    .orderBy(col("评分值").desc, col("评论数").cast("int").desc)
    .limit(20)
  
  topRatingDF.show(false)
  
  // 保存评分TOP20结果
  topRatingDF.write
    .option("header", "true")
    .mode("overwrite")
    .csv(s"$outputPath/rating_top20")
    
  // 2. 评论数TOP20
  println("=== 评论数TOP20 ===")
  val topCommentsDF = df
    .withColumn("评论数值", col("评论数").cast("int"))
    .select("店铺名称", "评分", "评论数", "人均消费", "类别", "地址")
    .orderBy(col("评论数值").desc)
    .limit(20)
    
  topCommentsDF.show(false)
  
  // 保存评论数TOP20结果
  topCommentsDF.write
    .option("header", "true")
    .mode("overwrite")
    .csv(s"$outputPath/comments_top20")
  
  // 3. 人均消费TOP20
  println("=== 人均消费TOP20 ===")
  val topPriceDF = df
    .withColumn("人均消费值", regexp_replace(col("人均消费"), "[^0-9]", "").cast("int"))
    .filter(col("人均消费值").isNotNull && col("人均消费值") > 0)
    .select("店铺名称", "评分", "评论数", "人均消费", "类别", "地址")
    .orderBy(col("人均消费值").desc)
    .limit(20)
    
  topPriceDF.show(false)
  
  // 保存人均消费TOP20结果
  topPriceDF.write
    .option("header", "true")
    .mode("overwrite")
    .csv(s"$outputPath/price_top20")
  
  println("所有分析任务完成，结果已保存到HDFS")
  
} catch {
  case e: Exception => 
    println(s"处理过程中发生错误: ${e.getMessage}")
    e.printStackTrace()
}
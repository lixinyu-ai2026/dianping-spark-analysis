// 导入必要的隐式转换
import spark.implicits._
import org.apache.spark.sql.functions._

// 设置输入输出路径
val hdfsPath = "/input/data.csv"
val outputPath = "/output"
println(s"正在读取文件: $hdfsPath")

try {
  // 读取CSV文件
  val df = spark.read
    .option("header", "true")
    .option("encoding", "UTF-8")
    .csv(hdfsPath)

  // 显示DataFrame的schema以验证数据读取是否正确
  println("\n=== 数据Schema ===")
  df.printSchema()

  // 显示前几行数据以验证内容
  println("\n=== 数据预览 ===")
  df.show(5, false)

  // 1. 类别词频统计
  println("\n=== 类别词频统计 ===")
  val categoryCount = df
    .groupBy("类别")
    .count()
    .orderBy(col("count").desc)
  
  categoryCount.show(20, false)
  
  // 保存类别词频统计结果
  categoryCount.write
    .mode("overwrite")
    .option("header", "true")
    .option("encoding", "UTF-8")
    .csv(s"$outputPath/category_frequency")

  // 2. 推荐菜词频统计（处理逗号分隔的多个菜品）
  println("\n=== 推荐菜词频统计 ===")
  
  // 定义UDF函数，将推荐菜字段拆分为多个菜品
  val splitDishes = udf((dishes: String) => {
    if (dishes == null || dishes.trim.isEmpty) Array.empty[String]
    else dishes.split("，|,").map(_.trim).filter(_.nonEmpty)
  })
  
  // 应用UDF函数拆分推荐菜
  val explodedDishesDF = df
    .withColumn("菜品", explode(splitDishes(col("推荐菜"))))
    .filter(col("菜品").isNotNull && length(col("菜品")) > 0 && col("菜品") =!= "无")
  
  // 统计菜品频次
  val dishCount = explodedDishesDF
    .groupBy("菜品")
    .count()
    .orderBy(col("count").desc)
  
  dishCount.show(20, false)
  
  // 保存推荐菜词频统计结果
  dishCount.write
    .mode("overwrite")
    .option("header", "true")
    .option("encoding", "UTF-8")
    .csv(s"$outputPath/dish_frequency")

  println("\n=== 所有结果已保存到HDFS ===")
  println(s"1. 类别词频统计：$outputPath/category_frequency")
  println(s"2. 推荐菜词频统计：$outputPath/dish_frequency")

} catch {
  case e: Exception => 
    println(s"发生错误: ${e.getMessage}")
    e.printStackTrace()
} 
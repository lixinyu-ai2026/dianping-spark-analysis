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

  // 将评分和人均消费转换为数值类型，正确处理人均消费数据
  val processedDF = df
    .withColumn("评分值", col("评分").cast("double"))
    // 由于人均消费已经是数值格式，直接转换为double类型即可
    .withColumn("人均消费值", col("人均消费").cast("double"))

  // 检查处理后的数据
  println("\n=== 处理后的数据示例 ===")
  processedDF.select("店铺名称", "评分值", "人均消费值").show(5)

  // 计算统计值
  println("\n=== 统计结果 ===")
  val statsDF = processedDF.select(
    max("评分值").as("最高评分"),
    round(avg("评分值"), 2).as("平均评分"),
    max("人均消费值").as("最高人均消费"),
    round(avg("人均消费值"), 2).as("平均人均消费")
  )
  
  // 显示结果
  statsDF.show(false)
  
  // 保存统计结果
  statsDF.write
    .mode("overwrite")
    .option("header", "true")
    .option("encoding", "UTF-8")
    .csv(s"$outputPath/statistics")

  println(s"\n统计结果已保存到HDFS: $outputPath/statistics")

} catch {
  case e: Exception => 
    println(s"发生错误: ${e.getMessage}")
    e.printStackTrace()
} 
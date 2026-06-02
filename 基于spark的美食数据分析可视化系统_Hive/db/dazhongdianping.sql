CREATE EXTERNAL TABLE tbl_user (
    user_name STRING,
    password STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

insert into tbl_user(user_name,password) values('zhangsan','123456');
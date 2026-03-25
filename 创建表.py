import pymysql

MY_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '123456',
    'database': 'tst_db',  # 修正：databases → database
    'charset': 'utf8mb4',
}


# 创建表
def create_table():
    # 表结构 SQL（示例：创建 users 表，包含 id、用户名、邮箱、创建时间）
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY COMMENT '用户ID',
        username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
        email VARCHAR(100) NOT NULL UNIQUE COMMENT '邮箱',
        age INT DEFAULT 0 COMMENT '年龄',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """

    conn = None
    cursor = None
    try:
        # 1. 连接数据库
        conn = pymysql.connect(**MY_CONFIG)
        # 2. 创建游标
        cursor = conn.cursor()
        # 3. 执行创建表SQL
        cursor.execute(create_table_sql)
        # 4. 提交事务（DDL语句会自动提交，但显式提交更规范）
        conn.commit()
        print("表创建成功！")
    except pymysql.MySQLError as e:
        # 处理异常
        print(f"创建表失败：{e}")
        if conn:
            conn.rollback()  # 回滚事务（DDL无需回滚，但保留容错逻辑）
    finally:
        # 5. 关闭游标和连接（释放资源）
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 调用函数创建表
if __name__ == "__main__":
    create_table()
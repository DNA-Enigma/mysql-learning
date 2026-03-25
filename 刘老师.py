import pymysql
from streamlit import connection
from twisted.conch.insults.window import cursor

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
    create_table_sql = """CREATE TABLE IF NOT EXISTS students (
        id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INT) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    cursor.execute(create_table_sql)
    connection.commit()
    cursor.close()
    connection.close()

if __name__ == "__main__":
    connection = pymysql.connect(**MY_CONFIG)
    cursor = connection.cursor()
    create_table()
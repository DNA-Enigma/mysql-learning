import pymysql
from streamlit import connection

from spider.post import result

MY_CONFIG = {
    'host' : 'localhost',
    'port' : 3306,
    'user' : 'root',
    'password' : '123456',
    'charset' : 'utf8mb4',
}

DATABASE_NAME = 'tst_db'




def create_database():
    connection = None
    cursor = None


    try:
        connection = pymysql.connect(**MY_CONFIG)
        # 创建游标
        cursor = connection.cursor()
        check_sql = f"SHOW DATABASES LIKE '{DATABASE_NAME}'"
        cursor.execute(check_sql)
        result = cursor.fetchone()

        if result:
            print('数据库已经存在')
        else:
            print('数据库不存在，开始创建')
    # 创建数据库
            create_sql = f"CREATE DATABASE {DATABASE_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            # 执行创建数据库的SQL
            cursor.execute(create_sql)
            print('数据库创建成功')
    # execute
        cursor.execute("SHOW DATABASES")
        databases = cursor.fetchall()
        print("已创建的数据库：", databases)
    finally:
        if cursor:
        # 关闭连接
            cursor.close()
        if connection:
            connection.close()



if __name__ == '__main__':
    create_database()






















import pandas as pd
from sqlalchemy import create_engine


# SQL setup
host_name = "localhost"
port = "3306"
user_id = "root"
pwd = "password"
dbname = "adventureworks"


def get_dataframe(user_id, pwd, host_name, db_name, sql_query):
    conn_str = f"mysql+pymysql://{user_id}:{pwd}@{host_name}/{db_name}"
    sqlEngine = create_engine(conn_str, pool_recycle=3600)
    connection = sqlEngine.connect()
    dframe = pd.read_sql(sql_query, connection)
    connection.close()
    
    return dframe

def split_df(df, num_partitions):
    count = len(df)
    partition_size = count // num_partitions
    partitions = []
    for i in range(num_partitions):
        start = i * partition_size
        end = start + partition_size if i < num_partitions - 1 else count
        partitions.append(df.iloc[start:end])
    return partitions

if __name__ == "__main__":
    sql_sod = "SELECT * FROM adventureworks.salesorderdetail;"
    df_sod = get_dataframe(user_id, pwd, host_name, dbname, sql_sod)
    partitions = split_df(df_sod, 10)
    for i, partition in enumerate(partitions):
        print(f"Partition {i+1}:")
        print(partition.head(2))
        print("\n")
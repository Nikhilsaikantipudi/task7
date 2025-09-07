import pandas as pd
from load import extract_from_mysql,connect_to_mysql,insert_data,load_to_sql
from transform import transaction_data


#extract from mysql
def main():

    mysql_engine=connect_to_mysql()
    sql_engine=load_to_sql()

    orders_df=extract_from_mysql(mysql_engine)
    #transformed_data
    df=transaction_data(orders_df)
    print (df)
    
    # 4️⃣ Load transformed data back into MySQL
    insert_data(sql_engine,df, 'cleaned_orders_data')
    print("Transformed data loaded into MySQL table: cleaned_orders_data")


if __name__=="__main__":
    main()

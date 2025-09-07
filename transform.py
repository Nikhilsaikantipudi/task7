import pandas as pd


#convert transaction_id to order_id,transaction_date to order_date
def transaction_data(td):
    td=td.rename(columns={'transaction_id':'order_id','transaction_date': 'order_date'})
    td=td.dropna(subset=['amount'])
    td = td.sort_values(by='amount' , ascending=True).reset_index(drop=True)
    return td

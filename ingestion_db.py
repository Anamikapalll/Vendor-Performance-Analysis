
import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

os.makedirs("logs",exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s -%(message)s",
    filemode="a"
 )
logging.info("Ingestion Process started")
engine = create_engine('sqlite:///inventory.db')

def ingest_db(df,table_name,engine):
    ''' this function will ingest the dataframe into database table'''
    df.to_sql(table_name,con = engine, if_exists =  'replace',index= False)
    
def load_raw_data():
    ''' this function will load CSVs as dataframe and ingest into db '''
    start = time.time()
    for file in os.listdir('C:/Users/User/Desktop/projects Folder(data analysis)/Vendor Performance Analysis Project/data/data'):
        if '.csv' in file:
            print(file)
            df = pd.read_csv(os.path.join('C:/Users/User/Desktop/projects Folder(data analysis)/Vendor Performance Analysis Project/data/data',file))
            logging.info(f'Ingesting {file} in db')
            print(df.shape)
            ingest_db(df,file[:-4],engine)
    end = time.time()
    total_time=(end-start)/60
    logging.info('------------- Ingestion Complete ------------')
    logging.info(f'/n Total Time taken: {total_time} minutes')
    
    if __name__ == '__main__':
        load_raw_data()

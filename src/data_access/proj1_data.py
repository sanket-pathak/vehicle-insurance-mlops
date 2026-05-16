import sys

from pandas import DataFrame

from src.configuration.mongo_db_connection import MongoDBClient
from src.constants import DATABASE_NAME
from src.exception import MyException
from src.logger import logging


class Proj1Data:
    def __init__(self, database_name: str = DATABASE_NAME) -> None:
        try:
            self.mongo_client = MongoDBClient(database_name=database_name)
            self.database = self.mongo_client.database
        except Exception as e:
            raise MyException(e, sys)

    def export_collection_as_dataframe(self, collection_name: str) -> DataFrame:
        try:
            logging.info(f"Loading collection '{collection_name}' from MongoDB database '{self.database.name}'.")
            collection = self.database[collection_name]
            records = list(collection.find())
            if not records:
                logging.warning(f"Collection '{collection_name}' is empty or not found.")
                return DataFrame()

            dataframe = DataFrame(records)
            if '_id' in dataframe.columns:
                dataframe = dataframe.drop(columns=['_id'])

            logging.info(f"Loaded {len(dataframe)} records from '{collection_name}'.")
            return dataframe
        except Exception as e:
            raise MyException(e, sys)

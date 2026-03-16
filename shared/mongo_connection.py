from pymongo import MongoClient
from logging import Logger
from shared.logger import log_event

class MongoManager:
    """
    Acts as MongoDb manager, Responsible for CRUD actions as well
    """
    def __init__(self, mongo_uri: str, logger: Logger):
        self.logger = logger
        try:
            self.client = MongoClient(mongo_uri)
            log_event(level='INFO', message='Mongo connection has made successfuly')
            self.logger.info(f'Mongo connection has made successfuly')
        except Exception as e:
            log_event(level='ERROR', message='Mongo connection has failed')
            self.logger.exception(f'Mongo connection has failed, Error: {str(e)}')
            raise

    def insert_document(self, database_name: str, collection_name: str, document: dict):
        """
        Inserts one document
        """
        try:
            database = self.client[database_name]
            collection = database[collection_name]
            collection.insert_one(document=document) 
            log_event(level='INFO', message=f'Document inserted to {collection_name}, document: {document}')
            self.logger.info(f'Document inserted to {collection_name}, document: {document}')
        except Exception as e:
            log_event(level='ERROR', message=f'Could not insert document to {collection_name}')
            self.logger.error(f'Could not insert document to {collection_name}, Error: {str(e)}')

    def update_document(self, database_name: str, collection_name: str, entity_id: str, field: str, value: str):
        """
        Updates one document
        """
        try:
            database = self.client[database_name]
            collection = database[collection_name]
            collection.update_one({"entity_id": entity_id}, {'$set': {field: value}})  
            log_event(level='WARNING', message=f'Document updated', extra_info={'entity_id': entity_id})
            self.logger.info(f'Document updated')
        except Exception as e:
            log_event(level='ERROR', message='Could not update document', extra_info={'entity_id': entity_id})
            self.logger.error(f'Could not update document, Error: {str(e)}')

    def check_if_destroyed(self, database_name: str, collection_name: str, entity_id: str):
        """
        Gets the last time a document with some entity_id was inserted, by timestamp field
        """
        database = self.client[database_name]
        collection = database[collection_name]
        return list(collection.find({'entity_id': entity_id, 'result': 'destroyed'}, {'_id': 0}))
    

    def get_previous_document_by_entity_id(self, database_name: str, collection_name: str, entity_id: str):
        database = self.client[database_name]
        collection = database[collection_name]
        res = list(collection.find({'entity_id': entity_id}, {'_id': 0}).sort({'timestamp': -1}).limit(1))
        if res:
            return res[0]
        return None
from logging import Logger
from shared.models import AttackData
from shared.mongo_connection import MongoManager
from shared.kafka_producer import KafkaProducer
from shared.logger import log_event


class ServiceManager:
    def __init__(self, mongo_manager: MongoManager, producer: KafkaProducer, logger: Logger):
        self.mongo_manager = mongo_manager
        self.producer = producer
        self.logger = logger

    def handle_event(self, event):
        """
        Handles attack event,
        Validates pydantic type,
        Updates has_been_attacked in intel_collection
        Inserts new document to attack_collection
        """

        # Dict instance validation
        if not isinstance(event, dict):
            self.producer.send_to_kafka(topic='intel_signals_dlq', event=event)
            log_event(level='ERROR', message='Data must be a dictionary')
            self.logger.error(f'Data must be a dictionary, got: {str(type(event))}')
            return
        
        # Pydantic validation
        try:
            pydantic_validated_event = AttackData(**event)
        except Exception as e:
            log_event(level='ERROR', message='Could not validate data types')
            self.logger.error(f'Could not validate data types, Error: {str(e)}')
            return

        # Converting to python object
        event = pydantic_validated_event.model_dump()

        # Setting has_been_attack field to True in intel_collection
        self.mongo_manager.update_document(
            database_name='digital_hunter', 
            collection_name='intel_collection',
            entity_id=event['entity_id'],
            field='has_been_attacked',
            value=True
        )

        # Inserting new document to attack_collection
        self.mongo_manager.insert_document(
            database_name='digital_hunter', 
            collection_name='attack_collection',
            document=event
        )
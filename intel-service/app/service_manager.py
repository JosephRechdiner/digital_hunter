from logging import Logger
from shared.models import IntelData
from shared.mongo_connection import MongoManager
from shared.kafka_producer import KafkaProducer
from shared.logger import log_event
from app.haversine import haversine_km


class ServiceManager:
    def __init__(self, mongo_manager: MongoManager, producer: KafkaProducer, logger: Logger):
        self.mongo_manager = mongo_manager
        self.producer = producer
        self.logger = logger

    def handle_event(self, event):
        """
        Handles intel event,
        Validates pydantic type,
        Makes logic calculations and saves into mongo.
        """

        # Dict instance validation
        if not isinstance(event, dict):
            self.producer.send_to_kafka(topic='intel_signals_dlq', event=event)
            log_event(level='ERROR', message='Data must be a dictionary')
            self.logger.error(f'Data must be a dictionary, got: {str(type(event))}')
            return
        
        # Pydantic validation
        try:
            pydantic_validated_event = IntelData(**event)
        except Exception as e:
            self.producer.send_to_kafka(topic='intel_signals_dlq', event=event)
            log_event(level='ERROR', message='Could not validate data types')
            self.logger.error(f'Could not validate data types, Error: {str(e)}')
            return
        
        # Converting to python object
        event = pydantic_validated_event.model_dump()

        # Checking if entity has destroyed
        if self.mongo_manager.check_if_destroyed(
            database_name='digital_hunter',
            collection_name='damage_collection',
            entity_id=event['entity_id']
        ):
            self.producer.send_to_kafka(topic='intel_signals_dlq', event=event)
            log_event(level='ERROR', message='Entity is already destroyed')
            self.logger.error('Entity is already destroyed')
            return
        
        # Getting latests document with same entity id, 
        previous_document = self.mongo_manager.get_previous_document_by_entity_id(
            database_name='digital_hunter', 
            collection_name='intel_collection',
            entity_id=event['entity_id']
            )
        
        # If its the first time
        if previous_document is None:
            event['priority_level'] = 99
        else:
            # If its not the first time, claculating distance
            event['distance'] = haversine_km(
                lat1=previous_document['reported_lat'],
                lon1=previous_document['reported_lon'],
                lat2=event['reported_lat'],
                lon2=event['reported_lon']
            )
            log_event(level='DEBUG', message='Distance has been calculated')
            self.logger.info('Distance has been calculated')

        # Saving into mongo
        self.mongo_manager.insert_document(
            database_name='digital_hunter',
            collection_name='intel_collection',
            document=event
        )
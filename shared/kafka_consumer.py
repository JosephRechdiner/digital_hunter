from shared.logger import log_event
from confluent_kafka import Consumer
from logging import Logger
import json

class KafkaConsumer:
    """
    Acts as kafka consumer manager, Resposible for consumer initialization and listening process handling
    """
    def __init__(self, bootstrap_servers: str, group_id: str, logger: Logger):
        self.topics = ['Intel', 'Attack', 'Damage']
        self.bootstrap_servers = bootstrap_servers
        self.group_id = group_id
        self.logger = logger
        self.is_running = True
        try:
            self.consumer = Consumer({
                'bootstrap.servers': self.bootstrap_servers,
                'group.id': self.group_id,
                "auto.offset.reset": "earliest"
                })    
            log_event(level='INFO', message='Consumer connection has made successfuly')
            self.logger.info(f'Consumer connection has made successfuly')
        except Exception as e:
            log_event(level='ERROR', message='Consumer connection has failed')
            self.logger.exception(f'Consumer connection has failed, Error: {str(e)}')
            raise
    
        
    def start(self, callback):
        """
        Starts consumer listening and sends event to callback function
        """
        self.consumer.subscribe(self.topics)
        log_event(level='INFO', message='Consumer subscription to topics has made successfuly')
        self.logger.info(f'Consumer subscription to topics has made successfuly, listening...')
        
        try:
            while self.is_running:
                msg = self.consumer.poll(1.0)
                if msg is None:
                    continue
                if msg.error():
                    print("Error:", msg.error())
                    continue

                try:
                    value = json.loads(msg.value().decode("utf-8"))
                    log_event(level='INFO', message=f'Msg decoded successfuly: {value}')
                    self.logger.info(f'Msg decoded successfuly: {value}')
                except Exception as e:
                    log_event(level='INFO', message='Consumer connection has failed')
                    self.logger.error(f'Consumer connection has failed, Error: {str(e)}')
                
                try:
                    value['source_topic'] = msg.topic()
                    callback(value)
                except Exception as e:
                    self.logger.error(f'Could not execute callback, Error: {str(e)}')

        finally:
            self.is_running = False

    def stop(self):
        """
        Stops consumer listening
        """
        log_event(level='INFO', message='Consumer is shutting down...')
        self.logger.info(f'Consumer is shutting down...')
        self.consumer.close()
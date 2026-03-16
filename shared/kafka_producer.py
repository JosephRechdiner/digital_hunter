from logging import Logger
from shared.logger import log_event
from confluent_kafka import Producer
import json

class KafkaProducer:
    """
    Acts as kafka producer manager, Resposible for producer initialization and sending data
    """
    def __init__(self, bootstrap_servers: str, logger: Logger):
        self.bootstrap_servers = bootstrap_servers
        self.logger = logger
        try:
            self.producer = Producer({'bootstrap.servers': self.bootstrap_servers})
            log_event(level='INFO', message='Producer connection has made successfuly')
            self.logger.info(f'Producer connection has made successfuly')
        except Exception as e:
            log_event(level='ERROR', message='Producer connection has failed')
            self.logger.exception(f'Producer connection has failed, Error: {str(e)}')
            raise

    def delivery_report(self, err, msg):
        """
        Acts as a callback function in order to see delivery status
        """
        if err:
            log_event(level='ERROR', message='Could not sand data to kafka')
            self.logger.error(f'Could not sand data to kafka')
        else:
            log_event(level='INFO', message=f"Delivered {msg.value().decode('utf-8')}", )
            self.logger.info(f"Delivered {msg.value().decode('utf-8')}")

    def send_to_kafka(self, topic, event):
        """
        Sends to kafka
        """
        try:
            encoded_value = json.dumps(event).encode('utf-8')
            self.producer.produce(topic=topic, value=encoded_value, callback=self.delivery_report)
            self.producer.poll(1.0)
        except Exception as e:
            log_event(level='ERROR', message='Could not encode data')
            self.logger.error(f'Could not encode data, Error: {str(e)}')
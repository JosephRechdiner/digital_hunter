from app.service_manager import ServiceManager
import logging
from shared.config import Config
from shared.kafka_producer import KafkaProducer
from shared.mongo_connection import MongoManager
from shared.kafka_consumer import KafkaConsumer


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('damage-service')

def main():
    logger = logger
    config = Config(logger=logger)
    config.validate()

    producer = KafkaProducer(
        bootstrap_servers=config.bootstrap_servers,
        logger=logger
        )
    
    mongo_manager = MongoManager(
        mongo_uri=config.mongo_uri,
        logger=logger
    )

    consumer = KafkaConsumer(
        bootstrap_servers=config.bootstrap_servers,
        topic='damage',
        group_id=config.group_id,
        logger=logger
        )

    manager = ServiceManager(
        mongo_manager=mongo_manager,
        producer=producer,
        logger=logger
    )

    consumer.start(manager.handle_event)

if __name__ == "__main__":
    main()
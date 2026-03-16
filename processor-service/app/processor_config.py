from logging import Logger
import os

class ProcessorConfig:
    """
    Acts as config loader and validator 
    """
    def __init__(self, logger: Logger):
        self.logger = logger

        self.bootstrap_servers = os.getenv('BOOTSTRAP_SERVERS')
        self.mongo_uri = os.getenv('MONGO_URI')
        self.group_id = os.getenv('GROUP_ID')

    def validate(self):
        """
        Validates all envs existing and raises error if not
        """
        missing = []

        if not self.bootstrap_servers:
            missing.append('BOOTSTRAP_SERVERS')
        if not self.mongo_uri:
            missing.append('MONGO_URI')
        if not self.group_id:
            missing.append('GROUP_ID')

        if missing:
            msg = '|'.join(missing) + ' missing'
            self.logger.exception(msg)
            raise ValueError(msg)

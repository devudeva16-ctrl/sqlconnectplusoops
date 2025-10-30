import mysql.connector
import configparser
import os

class DBconnection:
    __instance = None

    def __init__(self):
        if DBconnection.__instance is not None:
            raise Exception("This class is a singleton")
        else:
            # Read database configuration from db_config.ini
            config = configparser.ConfigParser()

            # Correctly use the config_path
            config_path = os.path.join(os.path.dirname(__file__), "..", "db_config.ini")
            if not os.path.exists(config_path):
                raise FileNotFoundError(f"Config file not found at {config_path}")
            
            config.read(config_path)

            # Connect to the database
            self.connection = mysql.connector.connect(
                host=config["mysql"]["host"],
                user=config["mysql"]["user"],
                password=config["mysql"]["password"],
                database=config["mysql"]["database"]
            )

            DBconnection.__instance = self

    @staticmethod
    def get_instance():
        if DBconnection.__instance is None:
            DBconnection()
        return DBconnection.__instance.connection

import os
from configparser import ConfigParser

def read_config(category, key):
    config = ConfigParser()
    config_path = os.path.dirname(os.path.abspath(__file__))
    ini_path =os.path.join(config_path, "..", "configurations", "config.ini")
    config.read(ini_path)
    return config.get(category, key)
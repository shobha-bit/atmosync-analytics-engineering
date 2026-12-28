
from config.settings import (
    KAFKA_BOOTSTRAP_SERVERS,
    KAFKA_SENSOR_TOPIC,
)

# Kafka broker configuration
KAFKA_CONFIG = {
    "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS
}

# Kafka topic for IoT sensor readings
SENSOR_TOPIC = KAFKA_SENSOR_TOPIC

# Consumer group
CONSUMER_GROUP_ID = "atmosync-sensor-consumer"

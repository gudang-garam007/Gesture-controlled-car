import paho.mqtt.publish as publish

MQTT_SERVER = "192.168.1.12"
MQTT_PATH = "test_channel"
import time

while True:
    publish.single(MQTT_PATH, "Hello Car!", hostname=MQTT_SERVER)
    time.sleep(3)
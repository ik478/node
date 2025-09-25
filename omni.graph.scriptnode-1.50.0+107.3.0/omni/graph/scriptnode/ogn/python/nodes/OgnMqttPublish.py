import paho.mqtt.client as mqtt

class OgnMqttPublish:
    @staticmethod
    def compute(db) -> bool:
        broker = db.inputs.broker
        topic = db.inputs.topic
        message = db.inputs.message

        try:
            client = mqtt.Client()
            client.connect(broker)
            client.publish(topic, message)
            client.disconnect()
        except Exception as e:
            print(f"[MQTT Publish] Error: {e}")
            return False

        # pass through execution
        db.outputs.execOut = db.inputs.execIn
        return True

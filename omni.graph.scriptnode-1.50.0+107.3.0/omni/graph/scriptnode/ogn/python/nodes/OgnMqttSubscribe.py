import paho.mqtt.client as mqtt

class OgnMqttSubscribe:
    _last_message = ""

    @staticmethod
    def _on_message(client, userdata, msg):
        OgnMqttSubscribe._last_message = msg.payload.decode("utf-8")

    @staticmethod
    def compute(db) -> bool:
        broker = db.inputs.broker
        topic = db.inputs.topic

        try:
            client = mqtt.Client()
            client.on_message = OgnMqttSubscribe._on_message
            client.connect(broker)
            client.subscribe(topic)
            client.loop_start()
        except Exception as e:
            print(f"[MQTT Subscribe] Error: {e}")
            return False

        db.outputs.message = OgnMqttSubscribe._last_message
        db.outputs.execOut = db.inputs.execIn
        return True

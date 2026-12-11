import json

from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "payment_events",
    bootstrap_servers="localhost:9092",
    group_id="allocation-service-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)


def listen_for_payment_events():
    print("Allocation Service is listening for payment events...")

    for message in consumer:
        payment_event = message.value
        print(f"Received payment event: {payment_event}")   
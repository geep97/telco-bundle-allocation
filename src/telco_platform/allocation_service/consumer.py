import json

from kafka import KafkaConsumer

from .allocation_processor import process_allocation
from .producer import publish_allocation_event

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
        allocation_result = process_allocation(payment_event)
        print(f"Processed allocation: {allocation_result}")
        publish_allocation_event(allocation_result)
        print("Allocation event published to Kafka topic!")
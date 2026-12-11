import json

from kafka import KafkaConsumer

from .payment_processor import process_payment
from .producer import publish_payment_event

consumer = KafkaConsumer(
    "purchase_events",
    bootstrap_servers="localhost:9092",
    group_id="payment-service-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

def listen_for_purchase_events():
    print("Payment Service is listening for purchase events...")

    for message in consumer:
        purchase_event = message.value
        print(f"Received purchase event: {purchase_event}")
        payment_result = process_payment(purchase_event)
        print(f"Processed payment: {payment_result}")
        publish_payment_event(payment_result)
        print("Payment event published to Kafka topic 'payment_events'.")
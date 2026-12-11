
import json

from kafka import KafkaConsumer

from .notification_processor import process_notification

consumer = KafkaConsumer(
    "allocation_events",
    bootstrap_servers="localhost:9092",
    group_id="notification-service-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)


def listen_for_allocation_events():
    print("Notification Service is listening for allocation events...")

    for message in consumer:
        allocation_event = message.value

        print(f"Received allocation event: {allocation_event}")
        
        notification_result = process_notification(allocation_event)
        print(f"Generated notification: {notification_result}")

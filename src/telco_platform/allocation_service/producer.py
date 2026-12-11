import json

from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)



def publish_allocation_event(event: dict):
    producer.send("allocation_events", value=event)
    producer.flush()
    
    
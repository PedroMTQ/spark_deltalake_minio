from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')  # serialize to bytes
)



def test():
    data = [
        {'name': 'Alice', 'age': 36},
        {'name': 'Bob', 'age': 45},
        {'name': 'Cathy', 'age': 29},
            ]
    for msg in data:
        producer.send('my-kafka-topic', msg)

    producer.flush()

test()
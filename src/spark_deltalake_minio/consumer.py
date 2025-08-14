from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'my-kafka-topic',
    bootstrap_servers='localhost:9092',
    consumer_timeout_ms=5000
)

for msg in consumer:
    print(msg.value)

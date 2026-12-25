from confluent_kafka import Consumer

c = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "analytics",            # the consumer group
    "auto.offset.reset": "earliest",  # new group? start from the beginning
})
c.subscribe(["orders"])

try:
    while True:
        msg = c.poll(1.0)  # wait up to 1 second for an event
        if msg is None:
            continue
        if msg.error():
            print(msg.error())
            continue
        print(msg.partition(), msg.offset(), msg.key(), msg.value())
finally:
    c.close()
from confluent_kafka import Producer

p = Producer({"bootstrap.servers": "localhost:9092"})

for status in ["placed", "cooking", "delivered"]:
    p.produce("orders", key="101", value=status)

p.flush()  # wait until everything is really sent
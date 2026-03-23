class MessageBus:
    def __init__(self):
        self.subscribers = {}  # {topic: [list of callbacks fns]}

    def subscribe(self, topic, callback):
        """Allow a device to listen for specific messages."""
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        self.subscribers[topic].append(callback)

    def publish(self, topic, data):
        """Send a message out to anyone listening to that topic."""
        if topic in self.subscribers:
            for callback in self.subscribers[topic]:
                callback(data)

class Bulb:
    def __init__(self, bulb_id, bus):
        self.bulb_id = bulb_id
        self.bus = bus
        self.brightness = 0
        
        # Subscribe to its own unique ID and a "broadcast" topic
        self.bus.subscribe(f"cmd/bulb/{self.bulb_id}", self.update)
        self.bus.subscribe("cmd/bulb/all", self.update)

    def update(self, payload):
        """Callback function triggered by the bus."""
        self.brightness = payload.get("brightness", 0)
        print(f"[Bulb {self.bulb_id}] Received event: Setting brightness to {self.brightness}%")

class MultiSwitch:
    def __init__(self, switch_id, bus, target_topic, positions=4):
        self.switch_id = switch_id
        self.bus = bus
        self.target_topic = target_topic # Who this switch connects to
        self.positions = positions

    def toggle(self, pos):
        """Publish a change event to the bus."""
        level = int((pos / (self.positions - 1)) * 100)
        print(f"\n[Switch {self.switch_id}] Publishing to {self.target_topic}: {level}%")
        
        # The switch doesn't hold a reference to bulbs, just sends a 'packet'
        payload = {"sender": self.switch_id, "brightness": level}
        self.bus.publish(self.target_topic, payload)

#  Setup
system_bus = MessageBus()

# Setup Devices (Subs)
bulb_1 = Bulb("001", system_bus)
bulb_2 = Bulb("002", system_bus)
bulb_3 = Bulb("003", system_bus)

# Setup Controllers 
bedside_switch = MultiSwitch("S1", system_bus, "cmd/bulb/001")

# Switch controls EVERY bulb via the broadcast topic
master_switch = MultiSwitch("MASTER", system_bus, "cmd/bulb/all")

# Execution
bedside_switch.toggle(3)  # Bulb 001 goes to 100%
master_switch.toggle(0)   # All bulbs receive the message


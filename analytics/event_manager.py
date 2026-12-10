class EventManager:

    def __init__(self):
        self.events = []

    def push_event(self, event):
        if event:
            self.events.append(event)

    def get_events(self):
        return self.events
class IdentityManager:

    def __init__(self):
        self.next_identity = 0

    def generate_identity(self):
        identity = f"person_{self.next_identity}"
        self.next_identity += 1
        return identity
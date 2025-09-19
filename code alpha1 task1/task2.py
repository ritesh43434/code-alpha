class MultiSend:
    def __init__(self):
        self.balances = {}  # address → balance

    def distribute(self, recipients, total_amount):
        if not recipients:
            raise ValueError("No recipients provided")

        share = total_amount / len(recipients)
        if share <= 0:
            raise ValueError("Insufficient Ether to distribute")

        for addr in recipients:
            self.balances[addr] = self.balances.get(addr, 0) + share


# Example usage
m = MultiSend()
m.distribute(["Alice", "Bob", "Charlie"], 90)
print(m.balances)  # {'Alice': 30.0, 'Bob': 30.0, 'Charlie': 30.0}

import time

class CryptoLocker:
    def __init__(self):
        self.locks = {}  # user → list of locks

    def lock_ether(self, user, amount, duration_minutes):
        if amount <= 0:
            raise ValueError("Must send some ETH")
        lock = {
            "amount": amount,
            "unlock_time": time.time() + (duration_minutes * 60),
            "is_token": False,
            "token_address": None,
        }
        self.locks.setdefault(user, []).append(lock)

    def lock_tokens(self, user, token_address, amount, duration_minutes):
        if amount <= 0:
            raise ValueError("Must lock some tokens")
        lock = {
            "amount": amount,
            "unlock_time": time.time() + (duration_minutes * 60),
            "is_token": True,
            "token_address": token_address,
        }
        self.locks.setdefault(user, []).append(lock)

    def withdraw(self, user, lock_index):
        if user not in self.locks or lock_index >= len(self.locks[user]):
            raise ValueError("Invalid lock index")

        lock = self.locks[user][lock_index]
        if lock["amount"] == 0:
            raise ValueError("Nothing to withdraw")
        if time.time() < lock["unlock_time"]:
            raise ValueError("Funds are still locked")

        amount = lock["amount"]
        lock["amount"] = 0  # mark as withdrawn
        return amount, lock["is_token"], lock["token_address"]

    def get_remaining_time(self, user, lock_index):
        lock = self.locks[user][lock_index]
        remaining = lock["unlock_time"] - time.time()
        return max(0, remaining)


# Example usage
c = CryptoLocker()
c.lock_ether("Alice", 100, 0.01)  # lock 100 ETH for ~0.6s
time.sleep(1)
print("Withdraw:", c.withdraw("Alice", 0))

import time

class PollingSystem:
    def __init__(self):
        self.polls = {}
        self.poll_count = 0

    def create_poll(self, title, options, duration_minutes):
        if len(options) < 2:
            raise ValueError("At least 2 options required")

        self.poll_count += 1
        end_time = time.time() + (duration_minutes * 60)
        self.polls[self.poll_count] = {
            "title": title,
            "options": options,
            "votes": {i: 0 for i in range(len(options))},
            "has_voted": {},
            "end_time": end_time,
        }
        return self.poll_count

    def vote(self, poll_id, user, option_index):
        poll = self.polls[poll_id]
        if time.time() >= poll["end_time"]:
            raise ValueError("Poll has ended")
        if user in poll["has_voted"]:
            raise ValueError("User already voted")
        if option_index not in poll["votes"]:
            raise ValueError("Invalid option")

        poll["votes"][option_index] += 1
        poll["has_voted"][user] = True

    def get_votes(self, poll_id, option_index):
        return self.polls[poll_id]["votes"][option_index]

    def get_winner(self, poll_id):
        poll = self.polls[poll_id]
        if time.time() < poll["end_time"]:
            raise ValueError("Poll is still ongoing")
        votes = poll["votes"]
        winner_index = max(votes, key=votes.get)
        return poll["options"][winner_index], votes[winner_index]


# Example usage
p = PollingSystem()
poll_id = p.create_poll("Favorite Language?", ["Python", "Solidity", "JavaScript"], 0.01)
p.vote(poll_id, "Alice", 0)
p.vote(poll_id, "Bob", 1)
time.sleep(1)  # wait for poll to end
print("Winner:", p.get_winner(poll_id))

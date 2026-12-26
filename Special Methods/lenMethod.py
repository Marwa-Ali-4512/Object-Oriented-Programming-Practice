class Team:
    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)


team = Team(["Marwa", "Ali", "Nadiya", "Ayesha"])

print("Team Members:", len(team))
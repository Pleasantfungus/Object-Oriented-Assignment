class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition

class NFLTeam:
    def __init__(self, teamName, playerList):
        self.teamName = teamName
        self.playerList = playerList

    def display_team(self):
        print("Team Name:", self.teamName)
        print("Players:")

        for player in self.playerList:
            print(player.playerName, "-", player.playerPosition)

player1 = Player("Joe Mama", "QB")
player2 = Player("Barry Sanders", "RB")
player3 = Player("Jerry Rice", "WR")
player4 = Player("Graham Gano", "K")

playerList = [player1, player2, player3, player4]

team = NFLTeam("The Boston Gang Stalkers", playerList)
team.display_team()
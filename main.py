class Team:
    def __init__(self,name,rating):
        self.name = name
        self.rating = rating       

class Match :
    def __init__(self,home_team,away_team,home_goals,away_goals):
        self.home_team = home_team
        self.away_team = away_team
        self.home_goals = home_goals
        self.away_goals = away_goals

class Elo:
    def __init__(self,k_friendly,k_league):
        self.k_friendly = k_friendly
        self.k_league = k_league

    def calculate_expected_score(self,home_team, away_team):
            return 1/(1+10**((away_team.rating - home_team.rating)/400))

barcelona = Team("Barcelona", 1800)
madrid = Team("Real Madrid", 1700)

elo = Elo(10,20)
expected = elo.calculate_expected_score(barcelona, madrid)

print(expected)
        
import pandas as pd

class NBABackend:
    def get_player_stats(self, player_name):
        # Docelowo: requests.get(ESPN_API)
        # Na razie: dane testowe
        data = {
            'Jeremy Sochan': {'points_avg': 11.5, 'rebounds_avg': 6.2},
            'Luka Doncic': {'points_avg': 33.9, 'rebounds_avg': 9.2}
        }
        return data.get(player_name, None)

    def get_betting_odds(self, player_name):
        # Docelowo: requests.get(Odds_API)
        # Przykład kursów na "Over points"
        odds = {
            'Jeremy Sochan': {'line': 12.5, 'over_odds': 1.90, 'under_odds': 1.80},
            'Luka Doncic': {'line': 34.5, 'over_odds': 1.85, 'under_odds': 1.95}
        }
        return odds.get(player_name, None)
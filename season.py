from __future__ import annotations
from data_structures.array_set import ArraySet
from data_structures.referential_array import ArrayR
from data_structures.array_list import ArrayList
from enums import TeamGameResult
from game_simulator import GameSimulator, GameSimulationOutcome
from dataclasses import dataclass
from team import Team

from data_structures import ArraySortedList # Imported ArraySortedList from data_structures
from data_structures import LinkedList  # Imported LinkedList from data_structures

@dataclass
class Game:
    """
    Simple container for a game between two teams.
    Both teams must be team objects, there cannot be a game without two teams.

    Note: Python will automatically generate the init for you.
    Use Game(home_team: Team, away_team: Team) to use this class.
    See: https://docs.python.org/3/library/dataclasses.html

    Do not make any changes to this class.
    """
    home_team: Team = None
    away_team: Team = None


class WeekOfGames:
    """
    Simple container for a week of games.

    A fixture must have at least one game.
    """

    def __init__(self, week: int, games: ArrayR[Game] | ArrayList[Game]) -> None:
        """
        Container for a week of games.

        Args:
            week (int): The week number.
            games (ArrayR[Game]): The games for this week.
        
        No complexity analysis is required for this function.
        Do not make any changes to this function.
        """
        self.games = games
        self.week: int = week
        self.current_index = 0

    def __iter__(self):
        """
        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self

    def __next__(self):
        """
        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        if self.current_index >= len(self.games):
            raise StopIteration
        else:
            game = self.games[self.current_index]
            self.current_index += 1
            return game

class Season:

    def __init__(self, teams: ArrayR[Team] | ArrayList[Team]) -> None:
        """
        Initializes the season with a schedule.

        Args:
            teams (ArrayR[Team]): The teams played in this season.

        Complexity:
            Best Case Complexity: O(n^2) where n is the number of teams in the season
            Worst Case Complexity: O(n^2) where n is the number of teams in the season

        Justification:
            Best and Worst Case Complexity is O(n^2) as the schedule generation for all teams: their games for all weeks, dominate all other complexity
        """
        self.teams = teams
        self.leaderboard = ArraySortedList()
        self.schedule = LinkedList()

        for team in teams:
            self.leaderboard.add(team)

        the_schedule = self._generate_schedule()

        for i in range(len(the_schedule)):
            games_for_week = WeekOfGames(i + 1, the_schedule[i])
            self.schedule.append(games_for_week)


    def _generate_schedule(self) -> ArrayList[ArrayList[Game]]:
        """
        Generates a schedule by generating all possible games between the teams.

        Return:
            ArrayList[ArrayList[Game]]: The schedule of the season.
                The outer array is the weeks in the season.
                The inner array is the games for that given week.

        Complexity:
            Best Case Complexity: O(N^2) where N is the number of teams in the season.
            Worst Case Complexity: O(N^2) where N is the number of teams in the season.
        
        Do not make any changes to this function.
        """
        num_teams: int = len(self.teams)
        weekly_games: ArrayList[ArrayList[Game]] = ArrayList()
        flipped_weeks: ArrayList[ArrayList[Game]] = ArrayList()
        games: ArrayList[Game] = ArrayList()

        # Generate all possible matchups (team1 vs team2, team2 vs team1, etc.)
        for i in range(num_teams):
            for j in range(i + 1, num_teams):
                games.append(Game(self.teams[i], self.teams[j]))

        # Allocate games into each week ensuring no team plays more than once in a week
        week: int = 0
        while games:
            current_week: ArrayList[Game] = ArrayList()
            flipped_week: ArrayList[Game] = ArrayList()
            used_teams: ArraySet = ArraySet(len(self.teams))

            week_game_no: int = 0
            for game in games:
                if game.home_team.name not in used_teams and game.away_team.name not in used_teams:
                    current_week.append(game)
                    used_teams.add(game.home_team.name)
                    used_teams.add(game.away_team.name)

                    flipped_week.append(Game(game.away_team, game.home_team))
                    games.remove(game)
                    week_game_no += 1

            weekly_games.append(current_week)
            flipped_weeks.append(flipped_week)
            week += 1

        for flipped_week in flipped_weeks:
            weekly_games.append(flipped_week)
        
        return weekly_games

    def simulate_season(self) -> None:
        """
        Simulates the season.

        Complexity:
            Assume GameSimulator.simulate() is O(1)
            Remember to define your variables in your complexity.

            Best Case Complexity: O((w * m) * (p + g + t log t))
            Worst Case Complexity: O((w * m) * (n + p + (g * p) + t^2))

            Where:
            w = the number of weeks in the schedule
            m = the number of games in a week
            p = the number of players in the position-specific LinkedList
            n = the number of positions in PlayerPosition
            g = the number of goal scorers
            e = number of players in home_players/away_players
            t = t is the number of teams on the leaderboard

        Justification:
            Best Case Complexity is O((w * m) * (p + g + t log t)) when:
            1. Loops through the number of weeks in the schedule, followed by the games in those weeks
            2. Immediately finds the player from the first position-specific LinkedList, in the first index traversed
            3. Immediately finds the scoring player for home_players or away_players after looping through all the scorers
            4. Adds results but this is O(1) so this is easily dominated
            5. Loops through the teams on the leaderboard to update and assign the teams back onto the leaderboard, updated team was added at the 'back'/front as
            there was an __lt__ method to invert how the comparison and assignment works; so no resorting

            Worst Case Complexity is O((w * m) * (n + p + (g * p) + t^2)) when:
            1. Loops through the number of weeks in the schedule, followed by the games in those weeks
            2. The function has to iterate for the length of self.players, find and insert all players from ALL position-specific LinkedLists from the ArrayR, 
            into an ArrayList to be returned. This happens when no positions are specified so all players are returned.
            3. Has to loop through the goal scorers and players in home_players/away_players, and gets the player at the last possible index/position
            4. Adds results but this is O(1) so this is easily dominated
            5. Loops through teh teams on the leaderboard to update and assign the teams back onto the leaderboard, updated team was added to the middle or 'front'/back as
            there was an __lt__ method to invert how the comparison and assignment works; so it has to resort again.
        """

        # Best and Worst Case Complexity: O(w * m) where w is the number of weeks in the schedule and m is the number of games in a week
        for week in self.schedule:
            for game in week:
                result = GameSimulator.simulate(game.home_team, game.away_team) # O(1)

                # Best Case Complexity: O(p) where p is the number of players in the position-specific LinkedList
                # Worst Case Complexity: O(n + p) where n is the number of positions in PlayerPosition and p is the number of players in the position-specific LinkedList
                home_players = game.home_team.get_players() 
                away_players = game.away_team.get_players()

                # Best Case Complexity: O(g) where g is the number of goal scorers
                # Worst Case Complexity: O(g * p) where g is the number of goals and e is the number of players in home_players/away_players
                for scorer in result.goal_scorers:
                    for player in home_players:
                        if player.name == scorer:
                            player.goals += 1
                            break
                for scorer in result.goal_scorers:
                    for player in away_players:
                        if player.name == scorer:
                            player.goals += 1
                            break
                
                # Best and Worst Case Complexity: O(1)
                if result.home_goals  > result.away_goals:
                    game.home_team.add_result(TeamGameResult.WIN)
                    game.away_team.add_result(TeamGameResult.LOSS)
                elif result.home_goals < result.away_goals:
                    game.home_team.add_result(TeamGameResult.LOSS)
                    game.away_team.add_result(TeamGameResult.WIN)
                else:
                    game.home_team.add_result(TeamGameResult.DRAW)
                    game.away_team.add_result(TeamGameResult.DRAW)
                
                # Best Case Complexity: O(t log t) where t is the number of teams on the leaderboard // Team is added at the back and does not require resorting
                # Worst Case Complexity: O(t^2) where t is the number of teams on the leaderboard // Team is added at the beginning and requires sorting
                new_sort = ArraySortedList()
                for team in self.leaderboard:
                    new_sort.add(team)
                    self.leaderboard = new_sort

    def delay_week_of_games(self, orig_week: int, new_week: int | None = None) -> None:
        """
        Delay a week of games from one week to another.

        Args:
            orig_week (int): The original week to move the games from.
            new_week (int or None): The new week to move the games to. If this is None, it moves the games to the end of the season.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(n) where n is the number of weeks in the schedule

        Justification:
            Best Case Complexity is O(1) as the week is deleted from the end and inserted at the end again so no resorting happens
            Worst Case Complexity is O(n) as the week is deleted from the start and reinserted at the end so there's a maximum number of resorting
        """
        orig_index = orig_week - 1

        delayed_game = self.schedule[orig_index]

        if new_week is None:
            self.schedule.delete_at_index(orig_index)
            self.schedule.insert(len(self.schedule), delayed_game)
        else:
            new_index = new_week - 1
            self.schedule.delete_at_index(orig_index)
            self.schedule.insert(new_index, delayed_game)

    def __len__(self) -> int:
        """
        Returns the number of teams in the season.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return len(self.teams)

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the season object.

        Complexity:
            Analysis not required.
        """
        return ""

    def __repr__(self) -> str:
        """Returns a string representation of the Season object.
        Useful for debugging or when the Season is held in another data structure."""
        return str(self)
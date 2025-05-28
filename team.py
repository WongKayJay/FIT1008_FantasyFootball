from __future__ import annotations

from data_structures.referential_array import ArrayR
from enums import TeamGameResult, PlayerPosition
from player import Player
from typing import Collection, TypeVar

from data_structures import LinkedList  # Imported Linkedlist from data_structures
from data_structures import CircularQueue   # Imported CircularQueue from data_structures
from data_structures import ArrayList   # Imported ArrayList from data_structures
from hashy_date_table import HashyDateTable  # Imported hash_table_linear_probing from data_structures

T = TypeVar("T")


class Team:
    def __init__(self, team_name: str, initial_players: ArrayR[Player], history_length: int) -> None:
        """
        Constructor for the Team class

        Args:
            team_name (str): The name of the team
            initial_players (ArrayR[Player]): The players the team starts with initially
            history_length (int): The number of `GameResult`s to store in the history

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n + m) where n is the number of player positions and m is the initial number of players to be added into a team
            Worst Case Complexity: O(n + m) where n is the number of player positions and m is the initial number of players to be added into a team

        Justification:
            Best and Worst Case Complexity is O(n + m) as the function iterates through the number of player positions to create an ArrayR that stores LinkedLists for each player position.
            It then populates the LinkedLists with the players based on their positions and contains attributes.
        """
        self.name = team_name
        self.players = ArrayR(len(PlayerPosition))

        # Creates separate LinkedList for each position and stores them in the self.players ArrayR
        for i in range(len(PlayerPosition)):
            self.players[i] = LinkedList()

        for player in initial_players:
            idx = self.position_index(player.position)
            self.players[idx].append(player)

        self.history_length = CircularQueue(history_length)
        self.points = 0
        self.posts = HashyDateTable()

    # Helper function to get the index of where the positional LinkedLists are stored in the ArrayR
    def position_index(self, position: PlayerPosition) -> int:
        """
        Finds the index of the player's position based on the PlayerPosition enum.
        
        Args:
            position (PlayerPosition): the position of the player on the team

        Returns:
            int: The index of the player's position in the ArrayR based on the PlayerPosition enum.

        Complexity:
            Best Case Complexity: O(1) when the first position equates to the position passed in
            Worst Case Complexity: O(n) where n is the number of positions in PlayerPosition

        Justification:
            Best Case is O(1) as the function immediately finds the position in the first iteration
            Worst Case Complexity is O(n) as the function iterates through all of PlayerPositions to find a matching position to return an index (at the end is worst).
        """
        index = 0
        for pos in PlayerPosition:
            if pos == position:
                return index
            index += 1

    def add_player(self, player: Player) -> None:
        """
        Adds a player to the team.

        Args:
            player (Player): The player to add

        Returns:
            None

        Complexity:
            Best Case Complexity: O(p) where p is the number of players in the position-specific LinkedList
            Worst Case Complexity: O(n + p) where n is the number of positions in PlayerPosition and p is the number of players in the position-specific LinkedList.

        Justification:
            Best Case Complexity is O(p) when the function immediately adds a player that doesn't exist in the first position-specific LinkedList from the ArrayR.
            Worst Case is O(n + p) as the function finds the correct LinkedList to add the player to and checks if the player already exists in the team.
        """
        idx = self.position_index(player.position)
        if player not in self.players[idx]:
            self.players[idx].append(player)
        else:
            raise ValueError("Player already exists in a team")

    def remove_player(self, player: Player) -> None:
        """
        Removes a player from the team.

        Args:
            player (Player): The player to remove

        Returns:
            None

        Complexity:
            Best Case Complexity: O(p) where p is the number of players in the position-specific LinkedList
            Worst Case Complexity: O(n + p) where n is the number of positions in PlayerPosition and p is the number of players in the position-specific LinkedList

        Justification:
            Best Case Complexity is O(p) when the function removes a player that exists from the first position-specific LinkedList in the ArrayR.
            Worst Case is O(n + p) as the function needs to find the correct LinkedList to remove the player from and checks if the player exists in the team.
        """
        idx = self.position_index(player.position)
        if player in self.players[idx]:
                self.players[idx].delete_at_index(self.players[idx].index(player))
        else:
            raise ValueError("Player not found in team")

    def get_players(self, position: PlayerPosition | None = None) -> Collection[Player]:
        """
        Returns the players of the team that play in the specified position.
        If position is None, it should return ALL players in the team.
        You may assume the position will always be valid.
        Args:
            position (PlayerPosition or None): The position of the players to return

        Returns:
            Collection[Player]: The players that play in the specified position
            held in a valid data structure provided to you within
            the data_structures folder.
            
            This includes the ArrayR, which was previously prohibited.

        Complexity:
            Best Case Complexity: O(p) where p is the number of players in the position-specific LinkedList
            Worst Case Complexity: O(n + p) where n is the number of positions in PlayerPosition and p is the number of players in the position-specific LinkedList

        Justification:
            Best Case Complexity is O(p) when the function returns the players in the first position-specific LinkedList in the ArrayR. This happens when a position is prompted
            Worst Case Complexity is O(n + p) where the function has to iterate for the length of self.players, find and insert all players from ALL position-specific
            LinkedLists from the ArrayR, into an ArrayList to be returned. This happens when no positions are specified so all players are returned.
        """
        player_list = ArrayList()
        current_index = 0
        if position is not None:
            idx = self.position_index(position)
            for player in self.players[idx]:
                player_list.insert(current_index, player)
                current_index += 1
            return player_list
        else:
            for i in range(len(self.players)):
                for player in self.players[i]:
                    player_list.insert(current_index, player)
                    current_index += 1
            return player_list
        
    def add_result(self, result: TeamGameResult) -> None:
        """
        Add the `result` to this `Team`'s history

        Args:
            result (GameResult): The result to add
            
        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Justification:
            Best and Worst Case Complexity is O(1) as the CircularQueue operations performed are all O(1) and only basic arithmetic operations are done.
        """
        if self.history_length.is_full():
            self.history_length.serve()
            
        self.history_length.append(result)
        self.points += result.value

    def get_history(self) -> Collection[TeamGameResult] | None:
        """
        Returns the `GameResult` history of the team.
        If the team has played less than this team's `history_length`,
        return all the result of all the games played so far.

        For example:
        If a team has only played 4 games and they have:
        Won the first, lost the second and third, and drawn the last,
        the result should be a container with 4 objects in this order:
        [GameResult.WIN, GameResult.LOSS, GameResult.LOSS, GameResult.DRAW]

        If this method is called before the team has played any games,
        return None the reason for this is explained in the specification.

        Returns:
            Collection[GameResult]: The most recent `GameResult`s for this team
            or
            None if the team has not played any games.

        Complexity:
            Best Case Complexity: O(1) when history length is 0
            Worst Case Complexity: O(h) where h is the number of results stored in self.history_length

        Justification:
            Best Case Complexity is O(1) when the history is empty so it immediately returns None.
            Worst Case Complexity is O(h) as the function will iterate through the self.history_length CircularQueue and copy the results onto an ArrayList
            to return the results
        """
        if len(self.history_length) == 0:
            return None
        else:
            result_data = ArrayList()
            temp = CircularQueue(len(self.history_length))
            for i in range(len(self.history_length)):
                data = self.history_length.serve()
                temp.append(data)
                result_data.insert(i, data)
            
            for i in range(len(temp)):
                data = temp.serve()
                self.history_length.append(data)
                
            return result_data
        
    def make_post(self, post_date: str, post_content: str) -> None:
        """
        Publish a team blog `post` for a particular `post_date`.
       
        A `Team` can have one published post per day. Any duplicate
        posts should overwrite the original post for that day.
        
        Args:
            `post_date` (`str`) - The date of the post
            `post_content` (`str`) - The content of the post
        
        Returns:
            None

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
            """
        self.posts[post_date] = post_content
         
    def __len__(self) -> int:
        """
        Returns the number of players in the team.

        Complexity:
            Best Case Complexity: O(n) where n is the total number of players in the team (loops through all the position-specific LinkedLists and gets the players from the LinkedLists)
            Worst Case Complexity: O(n) where n is the total number of players in the team (loops through all the position-specific LinkedLists and gets the players from the LinkedLists)

        Justification:
            Best and Worst Case Complexity is O(n) as the function first iterates through the number of position-specific LinkedLists in the ArrayR,
            then iterates and adds the players length of each position-specific LinkedList together, thereby making it iterate through all the players
            in the team, which makes O(n) where n is the total number of players in the team.
        """
        length = 0
        for i in range(len(self.players)):
            length += len(self.players[i])
        return length

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the team object.

        Complexity analysis not required.
        """
        return f"{self.name}, {self.points}"

    def __repr__(self) -> str:
        """Returns a string representation of the Team object.
        Useful for debugging or when the Team is held in another data structure.
        """
        return str(self)
    
    # Helper method to reverse leaderboard entries
    def __lt__(self, other: Team) -> bool:
        """
        Less than operator for sorting teams on the leaderboard but reversed logic where higher points come first then lower letters come first.

        Complexity:
            Best Case and Worst Case Complexity: O(1)
        """
        if self.points != other.points: # Points not same
            return self.points > other.points   # Inverted to sort in descending order where higher points comes first
        return self.name < other.name   
    
    def __eq__(self, other: Team) -> bool:
        """
        Equal operator for comparing team names.
        
        Complexity:
            Best Case and Worst Case Complexity: O(1)
        """
        return self.name == other.name
    
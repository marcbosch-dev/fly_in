# import models as m


class PathPlaner:
    def __init__(self, dist_to_goal: dict[str, int]):
        self.dist_to_goal = dist_to_goal
        self.zone_reservation: dict[tuple[str, int], int]
        self.conn_reservation: dict[tuple[tuple[str, str], int], int]

    

    
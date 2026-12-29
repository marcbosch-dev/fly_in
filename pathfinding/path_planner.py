import heapq
import models as m


class PathPlanner:
    """Plans conflict-free drone routes using Space-Time A*."""

    def __init__(
        self,
        game_map: m.Map,
        dist_to_goal: dict[str, int],
    ) -> None:
        self._map = game_map
        self.dist_to_goal = dist_to_goal
        # (zone_name, turn) -> number of drones occupying it
        self.zone_reservation: dict[tuple[str, int], int] = {}
        # ((origin, dest), turn) -> number of drones crossing it
        self.conn_reservation: dict[tuple[tuple[str, str], int], int] = {}
        # Index zones by name for fast lookup
        self._zones_by_name: dict[str, m.Zone] = {
            zone.name: zone for zone in self._map.zones
        }

    def find_drone_path(self) -> list[tuple[str, int]]:
        """Find the best conflict-free path for one drone."""
        start_name: str = next(
            zone.name
            for zone in self._map.zones
            if zone.type == m.z_types.START_ZONE
        )
        end_name: str = next(
            zone.name
            for zone in self._map.zones
            if zone.type == m.z_types.END_ZONE
        )

        # (f, priority_penalty, g, zone_name, turn)
        # priority_penalty: 0 if PRIORITY zone, 1 otherwise
        heap: list[tuple[int, int, int, str, int]] = [
            (self.dist_to_goal[start_name], 1, 0, start_name, 0)
        ]
        visited: set[tuple[str, int]] = set()
        came_from: dict[tuple[str, int], tuple[str, int]] = {}

        while heap:
            _, _, _, current_zone, current_turn = heapq.heappop(heap)
            state = (current_zone, current_turn)

            # 1. ¿Llegamos a la meta? Reconstruimos, reservamos y devolvemos
            if current_zone == end_name:
                path = self._reconstruct_path(came_from, state)
                self._reserve_path(path)
                return path

            # 2. Evitar re-explorar exactamente la misma (zona, turno)
            if state in visited:
                continue
            visited.add(state)

            # 3. Opción A: Esperar un turno en la misma zona
            wait_turn = current_turn + 1
            wait_state = (current_zone, wait_turn)
            current_zone_obj = self._zones_by_name[current_zone]
            wait_cap = current_zone_obj.max_capacity or len(self._map.drones)
            wait_occupied = self.zone_reservation.get(wait_state, 0)

            if wait_state not in visited and wait_occupied < wait_cap:
                if wait_state not in came_from:
                    came_from[wait_state] = state
                    wait_f = wait_turn + self.dist_to_goal[current_zone]
                    wait_priority = (
                        0 if current_zone_obj.type == m.z_types.PRIORITY else 1
                    )
                    heapq.heappush(
                        heap,
                        (
                            wait_f,
                            wait_priority,
                            wait_turn,
                            current_zone,
                            wait_turn,
                        ),
                    )

            # 4. Opción B: Moverse a cada vecino
            for neighbor_zone, conn in self._map.neighbors[current_zone]:
                neighbor_name = neighbor_zone.name
                move_cost = neighbor_zone.get_turn_movement_cost
                next_turn = current_turn + move_cost
                next_state = (neighbor_name, next_turn)

                if next_state in visited:
                    continue

                # Comprobar capacidad de la zona destino en next_turn
                zone_occupied = self.zone_reservation.get(next_state, 0)
                zone_cap = neighbor_zone.max_capacity or len(self._map.drones)
                if zone_occupied >= zone_cap:
                    continue

                # Comprobar capacidad de la conexión en current_turn
                edge_key = ((current_zone, neighbor_name), current_turn)
                edge_occupied = self.conn_reservation.get(edge_key, 0)
                edge_cap = conn.max_link_capacity or len(self._map.drones)
                if edge_occupied >= edge_cap:
                    continue

                if next_state not in came_from:
                    came_from[next_state] = state
                    next_f = next_turn + self.dist_to_goal[neighbor_name]
                    next_priority = (
                        0 if neighbor_zone.type == m.z_types.PRIORITY else 1
                    )
                    heapq.heappush(
                        heap,
                        (
                            next_f,
                            next_priority,
                            next_turn,
                            neighbor_name,
                            next_turn,
                        ),
                    )

        raise RuntimeError("No valid path found for drone")

    def _reconstruct_path(
        self,
        came_from: dict[tuple[str, int], tuple[str, int]],
        goal_state: tuple[str, int],
    ) -> list[tuple[str, int]]:
        """Walk backwards from goal_state to build the ordered route."""
        path: list[tuple[str, int]] = [goal_state]
        current = goal_state
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path

    def _reserve_path(self, path: list[tuple[str, int]]) -> None:
        """Register the chosen path in zone and connection reservations."""
        for i, (zone_name, turn) in enumerate(path):
            zone_obj = self._zones_by_name[zone_name]
            # Start y End suelen admitir múltiples drones simultáneos
            if zone_obj.type not in (m.z_types.START_ZONE, m.z_types.END_ZONE):
                self.zone_reservation[(zone_name, turn)] = (
                    self.zone_reservation.get((zone_name, turn), 0) + 1
                )

            # Reservar la conexión usada para llegar al siguiente paso
            if i + 1 < len(path):
                next_zone, _ = path[i + 1]
                if next_zone != zone_name:  # No es una espera
                    edge_key = ((zone_name, next_zone), turn)
                    self.conn_reservation[edge_key] = (
                        self.conn_reservation.get(edge_key, 0) + 1
                    )

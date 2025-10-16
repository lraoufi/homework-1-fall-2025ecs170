from tiles import TilesNode
from queue import PriorityQueue


def heuristic(node: TilesNode) -> int:
    """
    Evaluate the heuristic value of the current node.
    This implementation simply counts the number of misplaced tiles.

    Returns
    -------
    heuristic_value : int
        The heuristic value of the current node.
    """
    n = len(node.state)
    mis = 0
    for r in range(n):
        for c in range(n):
            val = node.state[r][c]
            if val == 0:
                continue
            gr, gc = (val - 1) // n, (val - 1) % n 
            if (r, c) != (gr , gc):
                 mis += 1
    return mis
    

def AStar(root, heuristic: callable) -> TilesNode or None: # type: ignore
    unexplored = PriorityQueue()
    counter = 0
    
    # HINT: PriorityQueue.put() takes a tuple as input
    # To sort the queue items, it uses the first element of each tuple
    # If the first elements are equal, it uses the second element, and so on
    # You may implement a counter to resolve ties
    explored = set()
    g_score = {root: 0}
    f0 = g_score[root] + heuristic(root)
    unexplored.put((f0, counter, root))

    while not unexplored.empty():
        _, _, current = unexplored.get()

        if current in explored:
            continue
        explored.add(current)

        if current.is_goal():
            return current.get_path()
        current_g = g_score[current]
        for child in current.get_children():
                tentative_g = g_score[current] + 1

                if child not in g_score or tentative_g < g_score [child]:
                    child.parent = current 
                    g_score[child] = tentative_g
                    f_child = tentative_g + heuristic(child)
                    counter += 1
                    unexplored.put((f_child, counter, child))

    return None  # return None if no path was found



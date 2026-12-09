class ChunkRoute:
    def __init__(self, chunks):
        raise NotImplementedError
    def __iter__(self):
        raise NotImplementedError


list(ChunkRoute([(1, 2), (1, 2), (7, 0)]))  # → [(1, 2), (1, 2), (7, 0)]
(lambda route: (next(iter(route)), list(route), list(route)))(ChunkRoute([(0, 0), (1, 0)]))  # → ((0, 0), [(0, 0), (1, 0)], [(0, 0), (1, 0)])
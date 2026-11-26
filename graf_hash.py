
class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):

        self.graf = {}
        self.m = 0

        # Afegir els vèrtexs
        if ln is not None:
            for x in ln:
                self.graf[x] = {}

        # Si no hi ha pesos, tots valen 1
        if lp is None:
            lp = [1] * len(lv) if lv is not None else []

        # Afegir les arestes
        if lv is not None:
            for (u, v), p in zip(lv, lp):

                if u not in self.graf:
                    self.graf[u] = {}

                if v not in self.graf:
                    self.graf[v] = {}

                if v not in self.graf[u]:
                    self.m += 1

                self.graf[u][v] = p
                self.graf[v][u] = p

    def insert_vertex(self, x):
        if x not in self.graf:
            self.graf[x] = {}

    def insert_edge(self, n1, n2, p=1):
        if n2 not in self.graf[n1]:
            self.m += 1

        self.graf[n1][n2] = p
        self.graf[n2][n1] = p
    
    def remove_edge(self, n1, n2):
        if n1 in self.graf and n2 in self.graf[n1]:
            del self.graf[n1][n2]
            del self.graf[n2][n1]
            self.m -= 1

    def remove_vertex(self, x):
        if x in self.graf:
            for vei in list(self.graf[x]):
                del self.graf[vei][x]
                self.m -= 1

            del self.graf[x]

    def has_edge(self, n1, n2):
        return n1 in self.graf and n2 in self.graf[n1]

    def weight(self, n1, n2):
        if n1 in self.graf:
            return self.graf[n1].get(n2)
        return None

    def degree(self, x):
        return len(self.graf[x])

    def num_vertices(self):
        return len(self.graf)

    def num_edges(self):
        return self.m

    def vertices(self):
        return iter(self.graf)

    def edges(self, x):
        return iter(self.graf[x])


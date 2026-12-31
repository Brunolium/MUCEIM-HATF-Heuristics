""" Clarke & Wright Savings Algorithm, 2023 (c) Angel A. Juan """
# Class code from slides 15-21, adapted for the 02b (25) activity.
# Lines marked with [D1], [D2] or [D4] differ from the original:
# [D1] script blocks turned into functions, so that any instance can be solved
# [D2] maps drawn before and during the merging process removed (they distort times)
# [D4] optional reversed order among edges with the same savings (ties)

from vrp_objects import Node, Edge, Route, Solution
from vrp_visualization import plot_map
import math
import operator

""" DICTIONARY OF INSTANCE NAMES AND ASSOCIATED VEHICLE CAPACITIES """
instances = {'A-n32-k5': 100, 'A-n38-k5': 100, 'A-n45-k7': 100, 'A-n55-k9': 100, 'A-n60-k9': 100,
    'A-n61-k9': 100, 'A-n65-k9': 100, 'A-n80-k10': 100, 'B-n50-k7': 100, 'B-n52-k7': 100, 'B-n57-k9': 100,
    'B-n78-k10': 100, 'E-n22-k4': 6000, 'E-n30-k3': 4500, 'E-n33-k4': 8000, 'E-n51-k5': 160, 'E-n76-k7': 220,
    'E-n76-k10': 140, 'E-n76-k14': 100, 'F-n45-k4': 2010, 'F-n72-k4': 30000, 'F-n135-k7': 2210,
    'M-n101-k10': 200, 'M-n121-k7': 200, 'P-n22-k8': 3000, 'P-n40-k5': 140, 'P-n50-k10': 100,
    'P-n55-k15': 70, 'P-n65-k10': 130, 'P-n70-k10': 135, 'P-n76-k4': 350, 'P-n76-k5': 280, 'P-n101-k4': 400}


""" READ NODES COORDINATES AND DEMANDS """
def readNodes(instanceName):  # [D1]
    fileName = f'vrp-data/{instanceName}_input_nodes.txt'
    with open(fileName) as instance:
        nodes = []
        for index, line in enumerate(instance):
            x, y, demand = tuple(float(value) for value in line.split())
            aNode = Node(index, x, y, demand)
            nodes.append(aNode)
    return nodes  # [D1]


def createSavingsList(nodes, reverseTies=False):  # [D1] [D4]
    """ CREATE EDGES CONNECTING EACH CUSTOMER WITH THE DEPOT (NODE 0) """
    depot = nodes[0]  # node 0 is the depot
    for node in nodes[1:]:  # excludes de depot
        dnEdge = Edge(depot, node)  # creates the (depot, node) edge (arc)
        ndEdge = Edge(node, depot)
        dnEdge.invEdge = ndEdge  # sets the inverse edge (arc)
        ndEdge.invEdge = dnEdge
        # compute the Euclidean distance as cost
        dnEdge.cost = math.sqrt((node.x - depot.x) ** 2 + (node.y - depot.y) ** 2)
        ndEdge.cost = dnEdge.cost  # assume symmetric costs
        # save in node a reference to the (depot, node) edge (arc)
        node.dnEdge = dnEdge
        node.ndEdge = ndEdge

    """ CREATE EDGES CONNECTING PAIRS OF CUSTOMERS AND COMPUTE SAVINGS LIST """
    savingsList = []
    for i in range(1, len(nodes) - 1):  # excludes de depot
        iNode = nodes[i]
        for j in range(i + 1, len(nodes)):
            jNode = nodes[j]
            ijEdge = Edge(iNode, jNode)  # creates the (i, j) edge
            jiEdge = Edge(jNode, iNode)
            ijEdge.invEdge = jiEdge  # sets the inverse edge (arc)
            jiEdge.invEdge = ijEdge
            # compute the Euclidean distance as cost
            ijEdge.cost = math.sqrt((jNode.x - iNode.x) ** 2 + (jNode.y - iNode.y) ** 2)
            jiEdge.cost = ijEdge.cost  # assume symmetric costs
            # compute savings as proposed by Clark & Wright
            ijEdge.savings = iNode.ndEdge.cost + jNode.dnEdge.cost - ijEdge.cost
            jiEdge.savings = ijEdge.savings
            # save one edge in the savings list
            savingsList.append(ijEdge)
    if reverseTies:  # [D4] the sort is stable, so this only changes the order of ties
        savingsList.reverse()  # [D4]
    # sort the list of edges from higher to lower savings
    savingsList.sort(key=operator.attrgetter("savings"), reverse=True)
    return savingsList  # [D1]


""" FUNCTION TO CHECK IF MERGING CONDITIONS ARE MET """
def checkMergingConditions(iNode, jNode, iRoute, jRoute, vehCap):  # [D1] vehCap
    # condition 1: iRoute and jRoute are not the same route object
    if iRoute == jRoute:
        return False
    # condition 2: both nodes are exterior nodes in their respective routes
    if iNode.isInterior or jNode.isInterior:
        return False
    # condition 3: demand after meging can be covered by a single vehicle
    if vehCap < iRoute.demand + jRoute.demand:
        return False
    # else, merging is feasible
    return True


""" FUNCTION THAT RETURNS THE EDGE IN A ROUTE CONTAINING AN EXTERNAL NODE AND THE DEPOT """
def getDepotEdge(aRoute, aNode, depot):  # [D1] depot
    origin = aRoute.edges[0].origin
    end = aRoute.edges[0].end
    if ((origin == aNode and end == depot) or (origin == depot and end == aNode)):
        return aRoute.edges[0]
    else:  # return last edge in aRoute
        return aRoute.edges[-1]


def cws(nodes, savingsList, vehCap):  # [D1]
    """ CONSTRUCT THE DUMMY SOLUTION """
    depot = nodes[0]  # [D1]
    sol = Solution()
    for node in nodes[1:]:  # excludes the depot
        dnEdge = node.dnEdge  # get the (depot, node) edge
        ndEdge = node.ndEdge
        dndRoute = Route()  # construct the route (depot, node, depot)
        dndRoute.edges.append(dnEdge)
        dndRoute.demand += node.demand
        dndRoute.cost += dnEdge.cost
        dndRoute.edges.append(ndEdge)
        dndRoute.cost += ndEdge.cost
        node.inRoute = dndRoute  # save in node a reference to its current route
        node.isInterior = False  # this node is currently exterior (connected to depot)
        sol.routes.append(dndRoute)  # add this route to the sol
        sol.cost += dndRoute.cost
        sol.demand += dndRoute.demand

    """ ITERATIVE ROUTE MERGING PROCESS """
    while len(savingsList) > 0:  # list is not empty
        ijEdge = savingsList.pop(0)  # select the next edge from the list
        # determine thje nodes i < j that define the edge
        iNode = ijEdge.origin
        jNode = ijEdge.end
        # determine the routes associated with each node
        iRoute = iNode.inRoute
        jRoute = jNode.inRoute
        # check if merge is possible
        isMergeFeasible = checkMergingConditions(iNode, jNode, iRoute, jRoute, vehCap)  # [D1]
        # if all necessary conditions are satisfied, merge
        if isMergeFeasible:
            # iRoute will contain either edge (depot, i) or edge (i, depot)
            iEdge = getDepotEdge(iRoute, iNode, depot)  # iEdge is either (0,i) or (i,0) [D1]
            # remove iEdge from iRoute and update iRoute cost
            iRoute.edges.remove(iEdge)
            iRoute.cost -= iEdge.cost
            # if there are multple edges in iRoute, then i will be interior
            if len(iRoute.edges) > 1:
                iNode.isInterior = True
            # if new iRoute does not start at 0 it must be reversed
            if iRoute.edges[0].origin != depot:
                iRoute.reverse()
            # jRoute will contain either edge (depot, j) or edge (j, depot)
            jEdge = getDepotEdge(jRoute, jNode, depot)  # jEdge is either (0,j) or (j,0) [D1]
            # remove jEdge from jRoute and update jRoute cost
            jRoute.edges.remove(jEdge)
            jRoute.cost -= jEdge.cost
            # if there are multiple edges in jRoute, the j will b einterior
            if len(jRoute.edges) > 1:
                jNode.isInterior = True
            # if new jRoute starts at 0 it must be reversed
            if jRoute.edges[0].origin == depot:
                jRoute.reverse()
            # add ijEdge to iRoute
            iRoute.edges.append(ijEdge)
            iRoute.cost += ijEdge.cost
            iRoute.demand += jNode.demand
            jNode.inRoute = iRoute
            # add jRoute to new iRoute
            for edge in jRoute.edges:
                iRoute.edges.append(edge)
                iRoute.cost += edge.cost
                iRoute.demand += edge.end.demand
                edge.end.inRoute = iRoute
            # delete jRoute from emerging sol
            sol.cost -= ijEdge.savings
            sol.routes.remove(jRoute)
    return sol  # [D1]


if __name__ == '__main__':  # [D1] solves one instance, as in class
    """ USER SELECTS THE INSTANCE """
    instanceName = 'A-n80-k10'
    if instanceName in instances:
        vehCap = instances[instanceName]
    else:
        print(f"Instance '{instanceName}' not found in the dictionary.")
    nodes = readNodes(instanceName)
    sol = cws(nodes, createSavingsList(nodes), vehCap)

    """ PRINT RESULTS """
    print(f'Instance: {instanceName}, Vehicle Capacity {vehCap}')
    print(f'Cost of C&W savings sol = {sol.cost:.2f}')
    for route in sol.routes:
        s = str(0)
        for edge in route.edges:
            s = s + '-' + str(edge.end.ID)
        print('Route: ' + s + ' || cost = ' + "{:.{}f}".format(route.cost, 2))

    """ PLOT MAP OF NODES WITH ROUTES """
    plot_map(nodes, sol=sol, instanceName=instanceName)

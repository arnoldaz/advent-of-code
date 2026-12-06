# pylint: disable-all

def parse_input(lines: list[str]) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}
    for line in lines:
        left, right = line.split("-")
        number_from, numbers_to = int(left), {int(x) for x in right.split(",")}
        
        if number_from in graph:
            graph[number_from] |= numbers_to
        else:
            graph[number_from] = numbers_to
        
        for number_to in numbers_to:
            if number_to in graph:
                graph[number_to] |= set([number_from])
            else:
                graph[number_to] = set([number_from])

    return graph

def silver_solution(lines: list[str]) -> int:
    graph = parse_input(lines)
    
    print(len(graph))
    
    while True:
        remove_keys: list[int] = []
        for key, value in graph.items():
            if len(value) < 4:
                remove_keys.append(key)
        
        for remove_key in remove_keys:
            del graph[remove_key]
            
        for key in list(graph.keys()):
            for remove_key in remove_keys:
                if remove_key in graph[key]:
                    graph[key] -= set([remove_key])
    
        if len(graph) == 1:
            break
    
        for key in list(graph.keys()):
            if len(graph[key]) == 0:
                del graph[key]
    
    print(graph)
    
    return next(iter(graph))

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321

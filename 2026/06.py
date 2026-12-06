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

def generate_neato_dot_file(graph: dict[int, set[int]]):
    # Use command "neato -Tpng -o temp/input-graph-2026.png temp/input_2026.dot" to generate image afterwards
    with open("temp/input_2026.dot", "w", encoding="utf-8") as file:
        file.write("graph connections {\n")
        file.write("    graph [ratio=1, normalize=true, overlap=false];\n")
        file.write("    node [ shape=box, fixedsize=true, width=0.8, height=0.8, style=filled, fillcolor=lightblue, fontsize=10 ];\n")
        for key, values in graph.items():
            color = "tomato" if key in [1, 2, 3, 2026] else "white"
            file.write(f'    "{key}" [fillcolor="{color}"];\n')
            
            for value in values:
                file.write(f"    {key} -- {value}\n")
        file.write("}\n")

def gold_solution(lines: list[str]) -> str:
    graph = parse_input(lines)
    # generate_neato_dot_file(graph)
    
    # required difference from 1 to 2 -> -18x +29y
    #       my difference from 1 to 2 -> +29x +18y
    # means I need to rotate 90 degrees left
    
    # after rotate my 1 is 28x 5y, 2 is 10x 34y
    # need +19x +25y to get correct values
    # after rotate 2026 is 23x 12y
    # answer is 42x 37y
    
    return "42,37"

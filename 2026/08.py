# pylint: disable-all

from math import sqrt


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].removeprefix("Seed: ")
    password_start = int(lines[1].removeprefix("Password start: "))
    password_length = int(lines[2].removeprefix("Password length: "))

    return seed, password_start, password_length

def silver_solution(lines: list[str]) -> str:
    seed, password_start, password_length = parse_input(lines)

    i = 0
    
    needed_length = password_start + password_length
    n = int(sqrt(needed_length * 2))
    print(f"{n=}")
    
    while len(seed) < password_start + password_length:
        seed += seed[i:i+i+1][::-1]
        i += 1
        n = int(sqrt((len(seed)-len("bvkfpthd")) * 2))
        print(f"{len(seed)=} {i=} {len(seed)-len("bvkfpthd")=} {(i)*(i+1)//2=} {((i)*(i+1)//2)+len("bvkfpthd")=} {n=}")
        
        
    print(f"{len(seed)=} {i=} {len(seed)-len("bvkfpthd")=} {(i)*(i+1)//2=} {n=}")
    
    print(password_start-1, password_start+password_length-1)
    
    return seed[password_start-1:password_start+password_length-1]

def gold_solution(lines: list[str]) -> int:
    seed, password_start, password_length = parse_input(lines)
    
    # password_start += 100000000000000
    
    x = int(sqrt((password_start + password_length) * 2)) - 1 # 52
    print(f"{x=}")
    
        
    # x = 14142135
    
    n = (x*(x+1)//2)+len(seed)
    print(f"{n=}")
    
    i = 0
    new_seed = seed[:]
    new_x = x+1
    while len(new_seed) < new_x *2:
        # print(f"{len(new_seed)=} {new_x*2}")
        new_seed += new_seed[i:i+i+1][::-1]
        i += 1

    print(f"{len(new_seed)=}")

    a = password_start - n
    print(f"{a=}")

    for aa in range(1, password_length+1):
    # for aa in range(-100, password_length+1+100):
        print("index ", x+1+x+1-a-aa, x+1, a, aa, " start at like ", n)
        print(new_seed[x+1+x+1-a-aa])
    print()

    # cdebcaaccdedebcaecdebcaaccedebcaeaaccdebcdeaccdae
    # edebcaac
    # caacdeba

    # x = x+1
    # n = (x*(x+1)//2)+len(seed)
    # print(f"{n=}")
    
    # while length < password_start + password_length:
    #     length = (n * (n+1)) // 2
    #     n += 1
    #     print(length)
    
    return -321


#          1         2         3         4         5         6
# 123456789012345678901234567890123456789012345678901234567890123456789
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
#               ^^^^^^^^                                     ^^^^^^^^

# cedebcaecccdebcdeaccdaecdebcaaccdebcdeaccaecdebcaaccdebcdebcaecdebcaaccdebcebcaecdebcaaccdedebcaecdebcaaccedebcaeaaccdebcdeaccdaecdebcaaccdebcdeaccaecdebcaaccdebcdebcaecdebcaaccdebcebcaecdebcaaccdedebcaecdebca

# 14142135 step

# Step 53:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
#           ^^^^^^^^^^^                                       vvvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

# Step 54:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
#            ^^^^^^^^^^^^                                       
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc 
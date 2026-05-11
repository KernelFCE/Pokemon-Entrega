# Sistema de elementos
elnum = {
    "fire": 0,
    "water": 1,
    "electric": 2,
    "plant": 3,
}
# Grafo de elementos (a,b) a -> b a es efectivo para b 
E = {(elnum[i[0]], elnum[i[1]]) for i in \
     {("fire","plant"),
     ("plant","water"),
     ("water","fire"),
     ("electric","water")}}

def is_Efective (e1: str,e2: str):
    e1, e2 = elnum[e1], elnum[e2]
    if (e1, e2) in E:
        return 1
    
    if (e2,e1) in E:
        return -1
    
    return 0
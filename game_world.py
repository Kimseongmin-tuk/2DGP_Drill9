world = [[], []]

# 월드에 객체 추가
def add_object(o, depth):
    world[depth].append(o)

# 월드 전체 객체 업데이트
def update():
    for layer in world:
     for o in layer:
         o.update()

# 월드 전체 객체 그리기
def render():
    for layer in world:
        for o in layer:
            o.draw()

# 월드 객체 제거
def remove_object(o):
    if o in world:
        world.remove(o)
    else:
        print("삭제하려는 객체가 월드에 없습니다.")
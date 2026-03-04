import pgzrun
import random

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
COLS = WIDTH // CELL_SIZE
ROWS = HEIGHT // CELL_SIZE

head = Actor('snake_head')
body = Actor('snake_body')
corner = Actor('snake_corner')  
tail = Actor('snake_tail')
apple = Actor('apple')

snake = [
    (COLS // 2, ROWS // 2),
    (COLS // 2 - 1, ROWS // 2),
    (COLS // 2 - 2, ROWS // 2),
    (COLS // 2 - 3, ROWS // 2)
]

direction = (1, 0)
next_direction = direction
apple_pos = None

move_timer = 0
MOVE_DELAY = 0.15

def cell_center(cell):
    return (
        cell[0] * CELL_SIZE + CELL_SIZE // 2,
        cell[1] * CELL_SIZE + CELL_SIZE // 2
    )

def vec(a, b):
    return (b[0] - a[0], b[1] - a[1])

def angle_from_dir(d):
    if d == (1, 0):    
        return 0
    if d == (0, 1):   
        return -90
    if d == (-1, 0):  
        return 180
    if d == (0, -1):  
        return 90     
    return 0

def place_apple():
    global apple_pos
    free = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in snake]
    apple_pos = random.choice(free) if free else None

place_apple()

def reset_game():
    global snake, direction, next_direction, move_timer

    snake = [
        (COLS // 2, ROWS // 2),
        (COLS // 2 - 1, ROWS // 2),
        (COLS // 2 - 2, ROWS // 2),
        (COLS // 2 - 3, ROWS // 2)
    ]

    direction = (1, 0)
    next_direction = direction
    move_timer = 0
    place_apple()

def update(dt):
    global move_timer, direction, next_direction

    move_timer += dt
    if move_timer < MOVE_DELAY:
        return

    move_timer = 0

    opposite = (-direction[0], -direction[1])
    if next_direction != opposite:
        direction = next_direction

    hx, hy = snake[0]
    new_head = (
        (hx + direction[0]) % COLS,
        (hy + direction[1]) % ROWS
    )

    if new_head in snake:
        reset_game()
        return

    snake.insert(0, new_head)

    if new_head == apple_pos:
        place_apple()
    else:
        snake.pop()

def on_key_down(key):
    global next_direction

    if key == keys.LEFT:
        next_direction = (-1, 0)
    elif key == keys.RIGHT:
        next_direction = (1, 0)
    elif key == keys.UP:
        next_direction = (0, -1)
    elif key == keys.DOWN:
        next_direction = (0, 1)

def draw():
    screen.clear()
    # apple
    if apple_pos:
        apple.pos = cell_center(apple_pos)
        apple.draw()
    # head
    head.pos = cell_center(snake[0])
    head.angle = angle_from_dir(direction)
    head.draw()
    # body
    for i in range(1, len(snake) - 1):
        prev = snake[i - 1]
        cur = snake[i]
        nxt = snake[i + 1]

        d1 = vec(cur, prev)
        d2 = vec(cur, nxt)
        # 
        if d1[0] == d2[0] or d1[1] == d2[1]:
            body.pos = cell_center(cur)
            if d1[0] != 0:
                body.angle = 0
            else:
                body.angle = 90
            body.draw()

        # corner
        else:
            corner.pos = cell_center(cur)
            s = {d1, d2}
            if {(1,0),(0,-1)} == s: corner.angle = 270
            elif {(0,-1),(-1,0)} == s: corner.angle = 0 
            elif {(-1,0),(0,1)} == s: corner.angle = 90 
            elif {(0,1),(1,0)} == s: corner.angle = 180 
            corner.draw()
    # tail
    if len(snake) > 1:
        last = snake[-1]
        before = snake[-2]

        d = vec(last, before)

        tail.pos = cell_center(last)
        tail.angle = angle_from_dir(d)
        tail.draw()

pgzrun.go()

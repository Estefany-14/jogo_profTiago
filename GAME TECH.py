from ursina import *

app = Ursina()


ground = Entity(model='plane', scale=(100, 1, 100), color=color.green, collider='box')


car = Entity(model='cube', color=color.red, scale=(2, 1, 4), position=(0, 0.5, 0), collider='box')

camera.parent = car
camera.position = (0, 5, -15)
camera.rotation_x = 15


car_speed = 5
turn_speed = 100

def update():

    if held_keys['w']:
        car.position += car.forward * time.dt * car_speed
    if held_keys['s']:
        car.position -= car.forward * time.dt * car_speed

    if held_keys['a']:
        car.rotation_y += time.dt * turn_speed
    if held_keys['d']:
        car.rotation_y -= time.dt * turn_speed

app.run()
import pygame
import Rooms

Rooms.room_manager.SwitchRooms(Rooms.Room1())

pygame.init()

while Rooms.Running:
    Rooms.room_manager.current.loop()

pygame.quit()
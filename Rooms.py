import pygame
from Objects import Actor
from Objects import Pipes
from Objects import Button
from enum import Enum

class State(Enum):
    Paused = 1
    Unpaused = 2
    GameOver = 3
Running = True
state = State.Unpaused

class Resume(Button):
    def OnClick(self):
        global state
        state = State.Unpaused

class Room:
    def __init__(self):
        pass

    def setup(self):
        pass

    def loop(self):
        pass

class RoomManager:
    current: Room

    def SwitchRooms(self, room: Room):
        self.current = room

        self.current.setup()

room_manager = RoomManager()

def update_image_scale(factor, original: pygame.Surface):
    new_width = int(original.get_width() * factor)
    new_height = int(original.get_height() * factor)

    return pygame.transform.smoothscale(original, (new_width, new_height))

class Room1(Room):
    screen: pygame.Surface
    clock: pygame.time.Clock
    run: int
    birb: Actor
    pipes: list
    gravity: pygame.Vector2
    resume: Button

    def setup(self):
        global Running
        self.screen = pygame.display.set_mode((800, 600))
        self.clock = pygame.time.Clock()
        self.resume = Resume(pygame.Vector2(400, 300), 140, 60, "Resume", fontSize=38)

        self.birb = Actor(pygame.Vector2(10, 100), update_image_scale(0.15, pygame.image.load("assets/birb.png").convert_alpha()), 51, 51, 6, 20)
        self.pipes = []
        self.birb.velocity = pygame.Vector2(0, 0)

        self.gravity = pygame.Vector2(0, 0.6)
        Running = True

        self.run = 0


    def loop(self):
        self.clock.tick(60)
        global Running
        global state

        match state:
            case State.Unpaused:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT: 
                        Running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.birb.velocity = pygame.Vector2(0, -10)
                        if event.key == pygame.K_ESCAPE:
                            match state:
                                case State.Paused: state = State.Unpaused
                                case State.Unpaused: state = State.Paused
                self.run += 1

                self.birb.velocity += self.gravity

                self.birb.Update()
                self.screen.fill((100, 150, 255, 255))
                for i in range(len(self.pipes) - 1, -1, -1):
                    self.pipes[i].position.x -= 3 
                    self.pipes[i].Update()
                    
                    if self.pipes[i].position.x < -120:
                        self.pipes.pop(i)

                if self.run >= 100:
                    self.pipes.append(Pipes(pygame.Vector2(800, 300)))
                    self.run = 0
                if self.birb.position.y > 600 or self.birb.position.y < 0: state = State.GameOver
            case State.Paused:
                for event in pygame.event.get():
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        mouse_x, mouse_y = pygame.mouse.get_pos()
                        if (self.resume.position.x - (self.resume.width * 0.5)) <= mouse_x <= (self.resume.position.x + (self.resume.width * 0.5)) and (self.resume.position.y - (self.resume.height * 0.5)) <= mouse_y <= (self.resume.position.y + (self.resume.height * 0.5)):
                            self.resume.OnClick()
                    if event.type == pygame.QUIT: 
                        Running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.birb.velocity = pygame.Vector2(0, -10)
                        if event.key == pygame.K_ESCAPE:
                            match state:
                                case State.Paused: state = State.Unpaused
                                case State.Unpaused: state = State.Paused
            case State.GameOver:
                state = State.Unpaused
                room_manager.current.setup()
                        
        self.birb.Draw(self.screen)

        for i in range(len(self.pipes) - 1, -1, -1):
            self.pipes[i].Draw(self.screen)

        if state == State.Paused: self.resume.Activate(self.screen)
        pygame.display.flip()
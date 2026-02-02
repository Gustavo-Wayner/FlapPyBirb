import pygame
import random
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

    def OnHover(self):
        self.display_height = self.height + 20
        self.display_width = self.width + 20

    def ReSet(self):
        self.display_height = self.height
        self.display_width = self.width
        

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
    score: int

    def setup(self):
        global Running
        self.score = 0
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

                    if self.pipes[i].upper_pipe.hitbox.colliderect(self.birb.hitbox) or self.pipes[i].lower_pipe.hitbox.colliderect(self.birb.hitbox):
                        state = State.GameOver
                    if not self.pipes[i].passed and self.pipes[i].position.x < -35:
                        self.score += 1
                        self.pipes[i].passed = True
                    
                    if self.pipes[i].position.x < -120:
                        self.pipes.pop(i)

                if self.run >= 100:
                    self.pipes.append(Pipes(pygame.Vector2(800, random.randint(175, 425))))
                    self.run = 0
                if self.birb.position.y > 680 or self.birb.position.y < -80: state = State.GameOver
            case State.Paused:
                mouse_x, mouse_y = pygame.mouse.get_pos()   
                for event in pygame.event.get():
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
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
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if (self.resume.position.x - (self.resume.width * 0.5)) <= mouse_x <= (self.resume.position.x + (self.resume.width * 0.5)) and (self.resume.position.y - (self.resume.height * 0.5)) <= mouse_y <= (self.resume.position.y + (self.resume.height * 0.5)):
                    self.resume.OnHover()
                else:
                    self.resume.ReSet()
                self.resume.Activate(self.screen)
                print(f"width {self.resume.width}, display {self.resume.display_width}")
                print(f"height {self.resume.height}, display {self.resume.display_height}")

            case State.GameOver:
                state = State.Unpaused
                room_manager.current.setup()
                        
        self.birb.Draw(self.screen)

        for i in range(len(self.pipes) - 1, -1, -1):
            self.pipes[i].Draw(self.screen)
        
        pygame.draw.rect(self.screen, pygame.Color(255, 255, 255, 255), pygame.Rect(0, 0, 40, 30), border_bottom_right_radius=5)
        font = pygame.font.SysFont(None, int(30))
        text_surface = font.render(str(self.score), True, pygame.Color(200, 0, 0, 255))
        text_rect = text_surface.get_rect(center=(20, 15))
        self.screen.blit(text_surface, text_rect)

        if state == State.Paused: self.resume.Activate(self.screen)
        pygame.display.flip()
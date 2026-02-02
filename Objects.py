import pygame
from pygame import Vector2

PIPE_OFFSET = 270
PIPE_HITBOX_WIDTH = 78
PIPE_HITBOX_HEIGHT = 326

def update_image_scale(factor, original: pygame.Surface):
    new_width = int(original.get_width() * factor)
    new_height = int(original.get_height() * factor)
    return pygame.transform.smoothscale(original, (new_width, new_height))

class Actor:
    position: pygame.Vector2
    velocity: pygame.Vector2
    sprite: pygame.Surface
    hitbox: pygame.Rect
    hitbox_width: int
    hitbox_height: int
    hitbox_off_x: int
    hitbox_off_y: int

    def __init__(self, position: pygame.Vector2, sprite: pygame.image, hbWidth, hbHeight, hbOffX, hbOffy, velocity: pygame.Vector2 = pygame.Vector2(0, 0)):
        self.sprite = sprite
        self.position = position
        self.velocity = velocity
        self.hitbox_width = hbWidth
        self.hitbox_height = hbHeight
        self.hitbox_off_x = hbOffX
        self.hitbox_off_y = hbOffy
        self.UpdateHb(hbWidth, hbHeight, hbOffX, hbOffy)

    def Draw(self, screen: pygame.Surface):
        screen.blit(self.sprite, (self.position.x + self.sprite.get_width() * 0.5, self.position.y - self.sprite.get_height() * 0.5))

    def DrawHb(self, screen: pygame.Surface):
        pygame.draw.rect(screen, (25, 25, 3, 255), self.hitbox, width=2)

    def Update(self):
        self.position += self.velocity
        self.UpdateHb(self.hitbox_width, self.hitbox_height, self.hitbox_off_x, self.hitbox_off_y)

    def UpdateHb(self, width, height, offset_x, offset_y):
        self.hitbox = pygame.Rect(self.position.x + self.sprite.get_width() * 0.5 + offset_x, self.position.y - self.sprite.get_height() * 0.5 + offset_y, width, height)



class Pipes:
    position: Vector2
    upper_pipe: Actor
    lower_pipe: Actor
    passed: bool

    def __init__(self, position: Vector2):
        self.position = position
        self.passed = False

        offsetU = -PIPE_OFFSET
        offsetL = PIPE_OFFSET

        self.upper_pipe = Actor(Vector2(self.position.x, self.position.y + offsetU), update_image_scale(0.15, pygame.image.load("assets/pipe.png").convert_alpha()), PIPE_HITBOX_WIDTH, PIPE_HITBOX_HEIGHT, 0, 0)
        
        pipe_img = pygame.image.load("assets/pipe.png").convert_alpha()
        pipe_img_scaled = update_image_scale(0.15, pipe_img)
        pipe_img_flipped = pygame.transform.flip(pipe_img_scaled, False, True)
        self.lower_pipe = Actor(Vector2(self.position.x, self.position.y + offsetL), pipe_img_flipped, PIPE_HITBOX_WIDTH, PIPE_HITBOX_HEIGHT, 0, 0)
    
    def Update(self):
        offsetU = -PIPE_OFFSET
        offsetL = PIPE_OFFSET
        self.upper_pipe.position = Vector2(self.position.x, self.position.y + offsetU)
        self.lower_pipe.position = Vector2(self.position.x, self.position.y + offsetL)
        self.upper_pipe.UpdateHb(PIPE_HITBOX_WIDTH, PIPE_HITBOX_HEIGHT, 0, 0)
        self.lower_pipe.UpdateHb(PIPE_HITBOX_WIDTH, PIPE_HITBOX_HEIGHT, 0, 0)

    
    def Draw(self, screen: pygame.Surface):
        self.upper_pipe.Draw(screen)
        self.lower_pipe.Draw(screen)
    
    def DrawHbs(self, screen: pygame.Surface):
        self.upper_pipe.DrawHb(screen)
        self.lower_pipe.DrawHb(screen)

class Button:
    position: Vector2
    width: float
    height: float
    text: str
    fontSize: float
    border: float
    radius: float
    color: pygame.Color
    text_color: pygame.Color
    display_width: float
    display_height: float

    def __init__(self, position: Vector2, width: float, height: float, text: str, color: pygame.Color = pygame.Color(255, 255, 255, 255), fontSize: float = 11, text_color: pygame.Color = pygame.Color(0, 0, 0, 255), border: float = 0, radius: float = -1):
        self.position = position
        self.width = width
        self.height = height
        self.text = text
        self.fontSize = fontSize
        self.border = border
        self.radius = radius
        self.text_color = text_color
        self.color = color
        self.display_height = height
        self.display_width = width

    def OnClick(self):
        pass

    def OnHover(self):
        pass

    def ReSet(self):
        pass 

    def Activate(self, screen: pygame.Surface, AntiAl: bool = True):
        pygame.draw.rect(screen,
                        self.color, 
                        pygame.Rect(self.position.x - (self.display_width * 0.5), self.position.y - (self.display_height * 0.5), self.display_width, self.display_height),
                        self.border,
                        self.radius)
        font = pygame.font.SysFont(None, int(self.fontSize))
        text_surface = font.render(self.text, AntiAl, self.text_color)
        text_rect = text_surface.get_rect(center=(self.position.x, self.position.y))
        screen.blit(text_surface, text_rect)
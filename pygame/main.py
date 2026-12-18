import pygame
import random
import math
import pytmx
pygame.init()
screen = pygame.display.set_mode((800, 600))
weapon_information = [
    ["Small gun", 10, 100, "small_gun.jpg", 0, 0, 0],
    ["Fire gun", 15, 100, "fire_gun.jpg", 0, 0, 60],
    ["Frozen weapon", 15, 100, "frozen_weapon.jpg", 0, 0, 60],
    ["Poison gun", 15, 100, "poison_gun.jpg", 0, 0, 60],
    ["Electric gun", 20, 100, "electric_gun.jpg", 0, 0, 0],
    ["Heavy gun", 50, 100, "heavy_gun.jpg", 0, 0, 0],
    ["Laser gun", 25, 100, "laser_gun.jpg", 0, 0, 0],
    ["Water gun", 12, 100, "water_gun.jpg", 0, 0, 30],
    ["Wind gun", 18, 100, "wind_gun.jpg", 0, 0, 0],
    ["Light gun", 30, 100, "light_gun.jpg", 0, 0, 0],
    ["Shadow gun", 28, 100, "shadow_gun.jpg", 0, 0, 30],
    ["Crystal gun", 22, 100, "crystal_gun.jpg", 0, 0, 0],
    ["Bright gun", 35, 100, "bright_gun.jpg", 0, 0, 0],
    ["Magic gun", 40, 100, "magic_gun.jpg", 0, 0, 60],
    ["Ice crystal gun", 25, 100, "ice_crystal_gun.jpg", 0, 0, 60],
    ["Thunder gun", 35, 100, "thunder_gun.jpg", 0, 0, 0],
    ["Rainbow gun", 20, 100, "rainbow_gun.jpg", 0, 0, 30],
    ["Golden gun", 45, 100, "golden_gun.jpg", 0, 0, 0]
]
print("Total weapons:", len(weapon_information))
for weapon in weapon_information:
    print(weapon[0])
enemy_information = [
    ["Dog", 5, 50, 2, "dog_enemy.jpg"],
    ["Soldier", 10, 100, 3, "soldier_enemy.jpg"],
    ["Magic monster", 8, 60, 4, "magic_monster.jpg"],
    ["Fire monster", 12, 80, 2, "fire_monster.jpg"],
    ["Big Monster", 30, 300, 2, "big_monster.jpg"],
    ["Bat Monster", 15, 100, 3, "bat_monster.jpg"],
    ["Ice Monster", 15, 120, 2, "ice_monster.jpg"],
    ["Poison Monster", 18, 90, 3, "poison_monster.jpg"],
    ["Ghost", 20, 100, 4, "ghost_enemy.jpg"],
    ["Stone Boss", 40, 500, 2, "stone_boss.jpg"],
    ["Wolf", 18, 130, 4, "wolf_monster.jpg"],
    ["Dark Monster", 22, 150, 3, "dark_monster.jpg"],
    ["Spider Monster", 16, 110, 4, "spider_monster.jpg"],
    ["Dragon", 30, 200, 3, "dragon_monster.jpg"],
    ["King Boss", 50, 800, 2, "king boss.jpg"]
]
print("Total enemies:", len(enemy_information))
for enemy in enemy_information:
    print(enemy[0])

class SpriteSheet():
    def __init__(self, image):
        self.sheet = image
    def get_image(self, frame,row, width, height, scale):
        individual_img = pygame.Surface((width, height)).convert_alpha()
        #create an empty picture
        individual_img.blit(self.sheet, (0, 0), ((frame * width), (row*height), width, height))
        #put the image to the picture
        individual_img = pygame.transform.scale(individual_img, (width * scale, height * scale))
        #change the size of the image
        return individual_img
#cut 1 frame from the sprite sheet
def load_character_animations(image_path):
    sprite_sheet_image = pygame.image.load(image_path).convert_alpha()
    Animation_object = SpriteSheet(sprite_sheet_image)
    Frames={}
    Frames["down"]=[Animation_object.get_image(i ,0, 64, 64, 0.5) for i in range(7)]
    Frames["left"]=[Animation_object.get_image(i ,1, 64, 64, 0.5) for i in range(7)]
    Frames["right"]=[Animation_object.get_image(i ,3, 64, 64, 0.5) for i in range(7)]
    Frames["up"]=[Animation_object.get_image(i ,2, 64, 64, 0.5) for i in range(7)]
    return Frames
    #load the image and cut it into  frames
character_animations = {
    "Bat Monster": load_character_animations("graphics/bat_monster.jpg"),
    "Big Monster": load_character_animations("graphics/big_monster boss.jpg"),
    "Dark Monster": load_character_animations("graphics/dark_monster.jpg"),
    "Dog": load_character_animations("graphics/dog_enemy.jpg"),
    "Dragon": load_character_animations("graphics/dragon_monster.jpg"),
    "Soldier": load_character_animations("graphics/soilder_enemy.jpg"),
    "Magic monster": load_character_animations("graphics/magic_monster.jpg"),
    "Fire monster": load_character_animations("graphics/fire_monster.jpg"),
    "Ice Monster": load_character_animations("graphics/ice_monster.jpg"),
    "Poison Monster": load_character_animations("graphics/poison_monster.jpg"),
    "Ghost": load_character_animations("graphics/ghost_enemy.jpg"),
    "Stone Boss": load_character_animations("graphics/stone_monster.jpg"),
    "Wolf": load_character_animations("graphics/wolf_monster.jpg"),
    "Spider Monster": load_character_animations("graphics/spider_monster.jpg"),
    "King Boss": load_character_animations("graphics/king boss.jpg")
}
class Enemy(pygame.sprite.Sprite):
    def __init__(self, enemy_information, spawning_location):
        super().__init__()
        self.name = enemy_information[0]
        self.damage = enemy_information[1]
        self.hp = enemy_information[2]
        self.speed = enemy_information[3]
        self.animation = character_animations[self.name]
        self.frame = 0
        self.direction = random.choice([
            [1, 0],
            [-1, 0],
            [0, 1],
            [0, -1]
        ])
        self.move_time = random.randint(30, 90)
        if self.direction==[1,0]:
            self.image=self.animation["right"][self.frame]
        elif self.direction==[-1,0]:
            self.image=self.animation["left"][self.frame]
        elif self.direction==[0,1]:
            self.image=self.animation["down"][self.frame]
        else:
            self.image=self.animation["up"][self.frame]
        self.rect = self.image.get_rect(center=spawning_location)
    def update(self):
        self.frame += 1
        if self.frame >= 7:
            self.frame = 0
        if self.direction==[1,0]:
            self.image=self.animation["right"][self.frame]
        elif self.direction==[-1,0]:
            self.image=self.animation["left"][self.frame]
        elif self.direction==[0,1]:
            self.image=self.animation["down"][self.frame]
        else:
            self.image=self.animation["up"][self.frame]
        self.move_time -= 1
        if self.move_time <= 0:
            self.direction = random.choice([
                [1, 0],
                [-1, 0],
                [0, 1],
                [0, -1]
            ])
            self.move_time = random.randint(30, 90)
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 800:
            self.rect.right = 800
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600
        if self.hp <= 0:
            self.kill()

    def attack(self, target):
        target.hp -= self.damage
       
Bullet_list = pygame.sprite.Group()
velocity = pygame.math.Vector2(0,0)
class Bullets(pygame.sprite.Sprite):
    def __init__(self, spawning_location, Direction):
       super().__init__()
       self.image = pygame.Surface([10, 10])
       self.image.fill((227, 174, 27))
       self.rect = self.image.get_rect(center=spawning_location)
       self.direction = Direction
    def update(self):
        self.rect.move_ip(self.direction)
        if self.rect.top < 0 or self.rect.left < 0 or self.rect.right > 800 or self.rect.bottom > 600:
           self.kill()


class Weapon(pygame.sprite.Sprite):
    def __init__(self,weapon_information,Image,spawning_location):
        super().__init__()
        self.name = weapon_information[0]
        self.damage = weapon_information[1]
        self.hp = weapon_information[2]
        self.image = Image
        self.physical_defence = weapon_information[4]
        self.magical_defence = weapon_information[5]
        self.special_effect = weapon_information[6]
        self.rect = self.image.get_rect(center=spawning_location)
        self.last_fire_time = 0
        self.fire_cooldown = 300
        self.bullet_speed = 10
    
    
    def create_bullet(self, player_location,direction):
        Bullet_list.add(Bullets(player_location,direction))
    
    def update(self):
        self.rect.move_ip(velocity)
   
    def show_information(self):
        print("Weapon:", self.name)
        print("Damage:", self.damage)
        print("HP:", self.hp)
        print("Special Effect:", self.special_effect)
    
    def fire(self, player_location, cursor_location):
       current_time = pygame.time.get_ticks()
       
       if current_time - self.last_fire_time < self.fire_cooldown:
           return
       direction = pygame.math.Vector2(cursor_location[0] - player_location[0], cursor_location[1] - player_location[1])
       
       if direction.length() == 0:
           return
       direction = direction.normalize()
       
       self.create_bullet(player_location, direction * self.bullet_speed)
       self.last_fire_time = current_time
    
    def attack(self, target):
       damage = max(1, self.damage - target.physical_defence)
       target.hp -= damage
 
class Block(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
       super().__init__()
       self.image = pygame.Surface([width, height])
       self.image.fill(color)
       self.rect = self.image.get_rect(center =(200, 300))
block1 = Block((255, 100, 98),10,10)

tiled_map1=pytmx.load_pygame('choose_char_MAP/choose_char.tmx', pixelalpha=True)
tiled_map2=pytmx.load_pygame('MAP1/m3.tmx', pixelalpha=True)
tiled_map3=pytmx.load_pygame('Map2/m5.tmx', pixelalpha=True)
map_number=0
map_list = [tiled_map1, tiled_map2,tiled_map3]
background = pygame.Surface((960,640)).convert_alpha()
Enemy_group = pygame.sprite.Group()
enemy_created = False
def draw_image_layers():
    current_map = map_list[map_number]
   
    background.fill((0,0,0))
    #drawing the pictures
    for layer in current_map.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
           #the position
            for x, y, gid in layer:
               #find the picture
                tile_image = current_map.get_tile_image_by_gid(gid)
                if tile_image:
                    pixel_x = x * current_map.tilewidth
                    pixel_y = y * current_map.tileheight
                    background.blit(tile_image, (pixel_x, pixel_y))
   
draw_image_layers()
class Block(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
       super().__init__()
       self.image = pygame.Surface([width, height])
       self.image.fill(color)
       self.rect = self.image.get_rect(center =(200, 300))

block1 = Block((255, 100, 98),10,10)
sprites_list1 = pygame.sprite.Group()
sprites_list1.add(block1)
Bullet_list = pygame.sprite.Group()

game_active = True
while game_active:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_active = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                if map_number < 2:
                    map_number += 1
                    Enemy_group.empty()
                    enemy_created = False
                    draw_image_layers()
            if event.key == pygame.K_LEFT:
                if map_number > 0:
                    map_number -= 1
                    Enemy_group.empty()
                    enemy_created = False
                   
    if (map_number ==1 or map_number==2) and enemy_created == False:
        for i in range(5):
            x = random.randint(100, 700)
            y = random.randint(100, 500)
            Enemy_group.add(Enemy(random.choice(enemy_information), (x, y)))
        enemy_created = True
    if map_number==0 or map_number==1 or map_number==2:
        screen.blit(pygame.transform.scale(background,(800,600)),(0,0))
   
    Enemy_group.update()
    for enemy in Enemy_group:
        screen.blit(enemy.image, enemy.rect)
    pygame.display.update()
    pygame.time.Clock().tick(60)



















































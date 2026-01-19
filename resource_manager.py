import random

class ResourceManager: 
    
    def __init__(self, starting_resources):
        self.builder = starting_resources.builder
        self.soldier = starting_resources.soldier
        self.citizen = starting_resources.citizen
        self.servant = starting_resources.servant
        self.brick = starting_resources.brick
    
    @property
    def get_builder(self):
        return self.builder
    
    @property
    def get_soldier(self):
        return self.soldier
    
    @property
    def get_citizen(self):
        return self.citizen
    
    @property
    def get_servant(self):
        return self.servant
    
    @property
    def get_brick(self):
        return self.brick
    
    @property
    def get_resources(self):
        resources = {"Builders": self.get_builder,
                     "Soldiers": self.get_soldier,
                     "Citizens": self.get_citizen,
                     "Servants": self.get_servant,
                     "Bricks": self.get_brick}
        return resources
    
    def modify_resource(self, modify):
        
        if (self.get_builder + modify.builder < 0):
            raise ValueError("Not enough builders")
        if (self.get_soldier + modify.soldier < 0):
            raise ValueError("Note enough soldiers")
        if (self.get_citizen + modify.citizen < 0):
            raise ValueError("Not enough citizens")
        if (self.get_servant + modify.servant < 0):
            raise ValueError("Note enough soldiers")
        if (self.get_brick + modify.brick < 0):
            raise ValueError("Not enough builders")
        
        self.builder += modify.builder
        self.soldier += modify.soldier
        self.citizen += modify.citizen
        self.servant += modify.servant
        self.brick += modify.brick
        
class RandomResources:
    def __init__(self):
        self.builder = random.randint(0,3)
        self.soldier = random.randint(0,3)
        self.citizen = random.randint(0,3)
        self.servant = random.randint(0,3)
        self.brick = random.randint(0,3)

        
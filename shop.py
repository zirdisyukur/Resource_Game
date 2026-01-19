class Shop():

    def __init__(self, max_level):
        self.max_level = max_level
        self.level = 0
        
    @property
    def get_buildable(self):
        return self.buildable
    
    @property
    def get_levels(self):
        return self.level
    
    @property
    def get_maxlevel(self):
        return self.max_level
    
    @property
    def get_costs(self):
        return self.cost
    
    @abstractmethod
    def level_up(self):
        pass
    
        
class Fort(Shop):
    
    cost_reward
    
    def __init__(self, max_level):
        super().__init__(max_level)
    
    def level_up(self):
        
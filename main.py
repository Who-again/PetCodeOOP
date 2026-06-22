class User:
    def __init__(self,
                 name,):
        self.name = name
        self.iq = 80
        self.eq = 80
        
    def learn(self):
        x = input("Are you sure you want to learn?")
        if x == "y" or x == "Y":
            self.iq += 20
            print(f"Wow your iq now is {self.iq}! so smart")
        elif x == "n" or x == "N":
            print("Whatta bum")
        else:
            print("Input does not exist")
            
def main():
    user = User("Ardiddy")
    
    user.learn()
    
main()
            
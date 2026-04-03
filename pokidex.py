trainer = input("Enter Your Name, Pokemon Trainer: ")
class Pokemon:
    def __init__(self, name, type):
       self.name = name
       self.type = type
   
class Pokedex:
   def __init__(self):
      self.my_team = []

   def run(self):
      while True:
         print(f"\nWelcome to your Pokedex, {trainer}")
         print("\n1. Catch a Pokemon")
         print("\n2. Show my team")
         print("\n3. Release a Pokemon")
         print("\n4. Exit")
         choice = input("\nPick your choice: ")

         if choice == "1":
            n = input("\nEnter the name of your Pokemon: ").lower()
            t = input("\nEnter the type of your Pokemon: ").lower()
            self.my_team.append(Pokemon(n , t))

         elif choice == "2":
            if not self.my_team:
               print("\nYour team is empty!")
            else:
                for team in self.my_team:
                   print(f"\n{team.name.capitalize()} is a {team.type} type Pokemon")

         elif choice == "3":
            if not self.my_team:
               print("\nYour team is empty!")
            else:
               delete_name = input("\nEnter the name of the Pokemon you want to release: ").lower()
               removing = next((p for p in self.my_team if p.name == delete_name), None)

               if removing:
                  self.my_team.remove(removing)
                  print(f"\nYou released {delete_name.capitalize()}")
               else:
                  print(f"\nYou don't have a {delete_name.capitalize()}")
            

         elif choice == "4":
            break
         
         else:
            print("Please enter from 1 to 4 only!")
            
my_app = Pokedex()
my_app.run()
print(f"All the best on your journey {trainer}")

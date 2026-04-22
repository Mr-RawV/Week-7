class User:
    pass
user1 = User()
user1.first_name="Dave"
user1.last_name="Bowman"
print(user1.first_name,user1.last_name)
user2 = User()
user2.first_name="Alex"
user2.last_name="Cole"
print(user2.first_name,user2.last_name)
user1.age=25
user2.favourite_book="ABC Book"
print(user1.first_name,user1.last_name,user1.age)
print(user2.first_name,user2.last_name,user2.favourite_book)
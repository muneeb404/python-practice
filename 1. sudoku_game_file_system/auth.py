class User:
  def __init__(self, username, password):
    self.__username = username
    self.__password = password
    self.__role = ""

  def get_users(self) -> list[str]:
    try:
      user_file_data = open("1. sudoku_game_file_system/users/users.txt", "r")
      content = user_file_data.readlines()
      return content
    except FileNotFoundError as e:
        print("Error:", e)
    finally:
        user_file_data.close()

  def get_user_role(self) -> str:
    return self.__role

  def login(self):
    try:
      user_data = self.get_users()

      for user in user_data:
        parts = user.strip().split(",")
        if len(parts) == 3:
          user_name, password, role = [item.strip() for item in parts]

          if user_name == self.__username and password == self.__password:
            self.__role = role
            return True

      print("\nUser Not Found. Invalid Data")
    except Exception as e:
      print(e)

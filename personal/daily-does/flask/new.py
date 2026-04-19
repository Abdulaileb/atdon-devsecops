from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    email: str
    age: int = 23


    def create_user(self):
        return f"User {self.name} with email {self.email} has been created."

def _clean_usr_input(user_input: str):
    try:
        parts = user_input.split(", ")
        
        data = {}
        for part in parts:
            key, value = part.split(": ")
            data[key.strip().lower()] = value.strip()
        
        mapping = {
            "id": int(data["id"]),
            "name": data["name"],
            "email": data["email"],
            "age": int(data["age"])
        }

        return User.model_validate(mapping)
    
    except (KeyError, ValueError, ValidationError) as e:
        print(f"Invalid input: {e}. Please ensure all fields (id, name, email, age) are provided with correct types.")
        # print("Invalid input format. Please enter details like:")
        print("Name: John, ID: 123, Email: john@gmail.com, Age: 25")
        return None
    

    
input_user = input("Enter user details (id: value, name: value, email: value, age: value): ")

data = _clean_usr_input(input_user)
print(data)


        


        # user_input_dict = user_input.model_f
        # user_convert = User.model_validate_json(user_input)
        
        # return user_convert
        # user_data = user_input.split(", ")
        # return {
        #     "id": int(user_data[0]),
        #     "name": user_data[1],
        #     "email": user_data[2],
        #     "age": int(user_data[3])
        # }
#         return parts
#     except (ValueError) as e:
#         print("Invalid input format. Please enter details in the format: id, name, email, age")
#         return None


# input_user = input("Enter user details (id, name, email, age): ")

# data = _clean_usr_input(input_user)


# # input_user.eval()
    
# # new_user = User(**input_user)
# # new_user = User.model_dump(input_user)
# # new_user = User.model_validate(input_user)
# # print(new_user)
# print(data)
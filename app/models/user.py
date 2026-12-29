from uuid import UUID, uuid4
from app.enums.user_role import UserRole
from app.exceptions.user_exceptions import UserValidationError
from app.exceptions.user_exceptions import InvalidUserStatusTransitionError

class User:
   def __init__(self,username: str, full_name: str, email: str, role: UserRole = UserRole.REQUESTER ) ->None:
   
      username = username.strip().lower()
      self._validate_username(username)
      self.username = username

      full_name = full_name.strip()
      self._validate_full_name(full_name)
      self.full_name = full_name


      email = email.strip()
      self._validate_email(email)
      local_part, domain = email.split("@")
      email = f"{local_part}@{domain.lower()}"
      self.email = email

      self.id: UUID = uuid4()
      if not isinstance(role,UserRole):
         raise TypeError("role must be a UserRole")
      self.role=role
      self.is_active: bool = True

   def _validate_username(self,username: str) -> None:
      if not username:
         raise UserValidationError("username cannot be empty")
      if len(username)<3:
         raise UserValidationError("username must contain at least 3 characters")
      if len(username)>30:
         raise UserValidationError("username must contain exceed 30 characters")

   def _validate_full_name(self,full_name: str) -> None:
      if not full_name:
         raise UserValidationError("full_name cannot be empty")
      if len(full_name)<2:
         raise UserValidationError("full_name must contain at least 2 characters")
      if len(full_name)>100:
         raise UserValidationError("full_name must contain exceed 100 characters") 

      
   def _validate_email(self,email: str) -> None:
      
      if not email:
         raise UserValidationError("email cannot be empty")
      if email.count("@")!=1:
         raise UserValidationError("email must contain just one @ characters")
      local_part, domain = email.split("@")
      if not local_part:
         raise UserValidationError("email must contain local part")   
      if not domain:
         raise UserValidationError("email must contain domain part")  
      if "." not in domain:
         raise UserValidationError("email domain must contain at least one dot")
      for character in email:
         if character.isspace():
            raise UserValidationError("email cannot contain whitespace")
      if len(email)>254:
         raise UserValidationError("email cannot exceed 254 characters")
        
   def activate(self) -> None:
        
        if self.is_active == True:
           raise InvalidUserStatusTransitionError("User account is already active")
        
        self.is_active = True

   def deactivate(self) -> None:

        if self.is_active == False:
           raise InvalidUserStatusTransitionError("User account is already deactivated")
         
        self.is_active = False

   def __str__(self) -> str:
      status="Active" if self.is_active else "Inactive"
      return f"{self.username} - {self.full_name} - {self.role.value} - {status}"

   def __repr__(self) -> str:
      return (
         f"User(id={self.id}, "
         f"username='{self.username}', "
         f"full_name='{self.full_name}', "
         f"role='{self.role.value}', "
         f"is_active={self.is_active})"
      )
      
   def __eq__(self,other):
      if not isinstance(other,User):
         return False
      return self.id == other.id
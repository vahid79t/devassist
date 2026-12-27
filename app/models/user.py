from uuid import UUID, uuid4
from app.enums.user_role import UserRole
from app.exceptions.user_exceptions import UserValidationError


class User:
   def __init__(self,username: str, full_name: str, email: str, role: UserRole = UserRole.REQUESTER ) ->None:
      self.username=username
      self.full_name=full_name
      self.email=email
      self.id: UUID = uuid4()
      if not isinstance(role,UserRole):
         raise TypeError("role must be a UserRole")
      self.role=role

   def _validation_username(self,username: str) -> None:
      if not username:
         


   def __eq__ (self,other):
      if not isinstance(other,User):
         return False
   
      return self.id == other.id

   
   
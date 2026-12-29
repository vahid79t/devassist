from app.enums.ticket_status import TicketStatus
from app.exceptions.ticket_exceptions import InvalidTicketStatusTransitionError
from app.exceptions.ticket_exceptions import TicketValidationError
from app.enums.ticket_priority import TicketPriority
from app.enums.ticket_category import TicketCategory
from uuid import UUID, uuid4 ###this for generating id 
from datetime import datetime
from app.models.user import User


class Ticket:
    def __init__(self, title: str, description: str, creator: User, priority: TicketPriority = TicketPriority.MEDIUM ,category: TicketCategory = TicketCategory.GENERAL, assignee: User | None = None ) -> None:
        
        title = title.strip()
        self._validate_title(title)
        self.title = title
        description = description.strip()
        self._validate_description(description)
        self.description = description

        
        self.status = TicketStatus.OPEN
        self.id: UUID = uuid4()

        if not isinstance(creator, User):
            raise TypeError("creator must be a User")
        self.creator = creator

        self.category = category
        self.created_at: datetime = datetime.now()
        self.updated_at: datetime = datetime.now()

        if assignee is not None and not isinstance(assignee, User):
            raise TypeError("assignee must be a User or None")
        self.assignee = assignee

        if not isinstance(priority, TicketPriority):
            raise TypeError("priority must be a TicketPriority")
        self.priority = priority
######################
    def _validate_description(self, description: str) -> None:
        if not description:
            raise TicketValidationError("description cannot be empty")
        if len(description) < 10:
            raise TicketValidationError("description must contain at least 10 characters")
        if len(description) > 2000:
            raise TicketValidationError("description cannot exceed 2000 characters")
######################
        
    def _validate_title(self, title: str) -> None:
        if not title:
            raise TicketValidationError("title cannot be empty")
        if len(title) < 5:
            raise TicketValidationError("title must contain at least 5 characters")

        if len(title) > 100:
            raise TicketValidationError("title cannot exceed 100 characters")   
######################
       
    def get_summary(self) -> str:
        return f"{self.title} - {self.description}"
######################

    def start_progress(self) -> None:
        
        if self.status != TicketStatus.OPEN:
            raise InvalidTicketStatusTransitionError(f"Cannot start progress from status '{self.status.value}'. "
            "Ticket must be 'open'.")
        self.status = TicketStatus.IN_PROGRESS
        self.updated_at = datetime.now()
######################

    def resolve(self) -> None:
       
        if self.status != TicketStatus.IN_PROGRESS:
            raise InvalidTicketStatusTransitionError(f"Cannot resolve ticket from status '{self.status.value}'. "
            "Ticket must be 'in_progress'.")
        self.status = TicketStatus.RESOLVED
        self.updated_at = datetime.now()
######################

    def __str__(self) -> str:
        return f"{self.title} - {self.priority.value} - {self.status.value}"
######################

    def __repr__(self) -> str:
        return (
            f"Ticket(id={self.id}, "
            f"title='{self.title}', "
            f"status='{self.status.value}', "
            f"priority='{self.priority.value}')"
        )
######################

    def __eq__(self, other) -> bool:
        if not isinstance(other, Ticket):
            return False

        return self.id == other.id
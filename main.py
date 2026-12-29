
from app.models.ticket import Ticket
from app.models.user import User
from app.enums.ticket_priority import TicketPriority
from app.enums.user_role import UserRole
from app.exceptions.user_exceptions import (
    UserValidationError,
    InvalidUserStatusTransitionError,
)


def main() -> None:
    print("DevAssist is starting...")

    # ==================================================
    # 1. Create User objects and use Enums
    # ==================================================

    user1 = User(
        username="vahid",
        full_name="Vahid Tavakoli",
        email="vahid@example.com",
    )

    user2 = User(
        username="majid",
        full_name="Majid Tavakoli",
        email="majid@example.com",
        role=UserRole.ENGINEER,
    )

    user3 = User(
        username="alex",
        full_name="Alex Smith",
        email="alex@example.com",
        role=UserRole.ADMIN,
    )

    print("\n--- User attributes ---")

    print(user1.username)
    print(user1.full_name)
    print(user1.email)

    # Enum name and value
    print(user2.role.name)
    print(user2.role.value)

    # ==================================================
    # 2. Lists and for loops
    # ==================================================

    print("\n--- User list ---")

    users = [user1, user2, user3]

    for user in users:
        print(user)

    # ==================================================
    # 3. UUID and type inspection
    # ==================================================

    print("\n--- UUID ---")

    print(user1.id)
    print(user2.id)
    print(user1.id == user2.id)
    print(type(user1.id))

    # ==================================================
    # 4. Dunder methods
    # ==================================================

    print("\n--- Dunder methods ---")

    # __str__: Human-readable representation
    print(user1)
    print(str(user1))

    # __repr__: Developer-friendly representation
    print(repr(user1))

    # Lists use __repr__ for their elements
    print(users)

    # __eq__: Compare objects based on our business rule
    print(user1 == user1)       # True
    print(user1 == user2)       # False
    print(user1 == "vahid")     # False

    # is: Check whether references point to the same object
    same_user = user1

    print(user1 is same_user)   # True
    print(user1 is user2)       # False

    # ==================================================
    # 5. User normalization and validation
    # ==================================================

    print("\n--- User normalization ---")

    try:
        valid_user = User(
            username="  DAVID  ",
            full_name="  David Smith  ",
            email="  david@EXAMPLE.COM  ",
        )

        print("User created successfully")
        print(valid_user.username)
        print(valid_user.full_name)
        print(valid_user.email)

    except UserValidationError as e:
        print(f"Validation failed: {e}")

    # Intentionally create an invalid user
    print("\n--- Invalid user test ---")

    try:
        invalid_user = User(
            username="",
            full_name="Test User",
            email="test@example.com",
        )

        print("TEST FAILED: Invalid username accepted")

    except UserValidationError as e:

        # Inspect the exception object
        print(type(e))
        print(type(e).__name__)
        print(str(e))
        print(e.args)

        print(f"TEST PASSED: {e}")

    # ==================================================
    # 6. Account activation and deactivation
    # ==================================================

    print("\n--- Account lifecycle ---")

    print(user1.is_active)       # True

    user1.deactivate()
    print(user1.is_active)       # False

    user1.activate()
    print(user1.is_active)       # True

    # Intentionally attempt an invalid state transition
    try:
        user1.activate()

        print("TEST FAILED: Already active user activated")

    except InvalidUserStatusTransitionError as e:
        print(f"TEST PASSED: {e}")

    # ==================================================
    # 7. Create Ticket objects
    # ==================================================

    print("\n--- Ticket creation ---")

    ticket1 = Ticket(
        title="Kubernetes pod is restarting",
        description="The pod enters CrashLoopBackOff after deployment.",
        creator=user1,
        priority=TicketPriority.LOW,
    )

    ticket2 = Ticket(
        title="Production server is down",
        description="All production users are affected.",
        creator=user1,
        priority=TicketPriority.CRITICAL,
    )

    ticket3 = Ticket(
        title="Network connection failure",
        description="The application cannot connect to the server.",
        creator=user2,
        priority=TicketPriority.HIGH,
    )

    # Default priority is MEDIUM
    ticket4 = Ticket(
        title="Application configuration issue",
        description="The application configuration requires investigation.",
        creator=user3,
    )

    # ==================================================
    # 8. Ticket collections and loops
    # ==================================================

    print("\n--- Ticket list ---")

    tickets = [ticket1, ticket2, ticket3, ticket4]

    for ticket in tickets:
        print(ticket)

    # Access individual attributes inside a loop
    for ticket in tickets:
        print(f"{ticket.title}: {ticket.priority.value}")

    # ==================================================
    # 9. Ticket attributes and datetime
    # ==================================================

    print("\n--- Ticket attributes ---")

    print(ticket1.id)
    print(ticket1.title)
    print(ticket1.description)
    print(ticket1.category.value)
    print(ticket1.priority.value)
    print(ticket1.status.value)
    print(ticket1.created_at)
    print(ticket1.updated_at)

    # Access individual datetime components
    print(ticket1.created_at.year)
    print(ticket1.created_at.month)
    print(ticket1.created_at.day)
    print(ticket1.created_at.hour)
    print(ticket1.created_at.minute)
    print(ticket1.created_at.second)

    # Format a datetime object
    print(ticket1.created_at.strftime("%Y-%m-%d %H:%M:%S"))

    # ==================================================
    # 10. Ticket dunder methods
    # ==================================================

    print("\n--- Ticket dunder methods ---")

    print(str(ticket1))
    print(repr(ticket1))

    print(ticket1 == ticket1)    # True
    print(ticket1 == ticket2)    # False
    print(ticket1 is ticket2)    # False

    # ==================================================
    # 11. Ticket lifecycle
    # ==================================================

    print("\n--- Ticket lifecycle ---")

    print(ticket1.status.value)  # open

    ticket1.start_progress()
    print(ticket1.status.value)  # in_progress

    ticket1.resolve()
    print(ticket1.status.value)  # resolved

    print(ticket1.updated_at)

    # ==================================================
    # 12. Object relationships: Ticket and User
    # ==================================================

    print("\n--- Ticket creator relationship ---")

    print(ticket1.creator.username)
    print(ticket1.creator.full_name)
    print(ticket1.creator.email)
    print(ticket1.creator.id)
    print(ticket1.creator.role.value)
    print(ticket1.creator.is_active)

    print(type(ticket1.creator))

    # Both references point to the same User object
    print(ticket1.creator is user1)  # True

    # Display each ticket and its creator
    for ticket in tickets:
        print(f"{ticket.title} | Creator: {ticket.creator.username}")

    # ==================================================
    # 13. Creator type validation
    # ==================================================

    print("\n--- Invalid creator test ---")

    try:
        invalid_ticket = Ticket(
            title="Kubernetes pod is restarting",
            description="The pod enters CrashLoopBackOff after deployment.",
            creator="Vahid",
        )

        print("TEST FAILED: Invalid creator accepted")

    except TypeError as e:
        print(f"TEST PASSED: {e}")

    ticket5 = Ticket(
        title="Database connection failure",
        description="The application cannot connect to PostgreSQL.",
        creator=user1,
        assignee=user2,
    )

    print(ticket5.assignee.username)
    print(ticket5.assignee.role.value)
    print(ticket5.assignee is user2)

    ticket6 = Ticket(
        title="Server performance issue",
        description="The server is experiencing high CPU usage.",
        creator=user1,
    )

    print(ticket6.assignee)
    print(ticket6.assignee is None)

    try:
        ticket7 = Ticket(
            title="Network connection failure",
            description="The server cannot reach the gateway.",
            creator=user1,
            assignee="Majid",
        )

        print("TEST FAILED: Invalid assignee accepted")

    except TypeError as e:
        print(f"TEST PASSED: {e}")


if __name__ == "__main__":
    main()

from app.models.ticket import Ticket
from app.enums.ticket_priority import TicketPriority
from app.models.user import User
from app.enums.user_role import UserRole
from app.exceptions.user_exceptions import UserValidationError
from app.exceptions.user_exceptions import InvalidUserStatusTransitionError

def main() -> None:
    print("DevAssist is starting...")

    title = "Kubernetes pod is restarting"
    description = "The pod enters CrashLoopBackOff after deployment."

    ticket1 = Ticket(title, description,creator="Vahid", priority=TicketPriority.LOW)

    print("Ticket 1:")
    print(ticket1.priority.value)

    ticket2 = Ticket(
        "Production is down",
        "All users are affected.",creator="Vahid",
    )

    print("Ticket 2:")
    print(ticket2.priority.value)

    ticket3 = Ticket(
        "Production is not available ",
        "All users are affected.",
        priority=TicketPriority.HIGH,creator="Vahid",
    )

    print("Ticket 3:")
    print(ticket3.priority.value)

    ticket4 = Ticket(
        "Production is inprogress ",
        "All users are affected.",
        priority=TicketPriority.CRITICAL,creator="Vahid",
    )

    print("Ticket 4:")
    print(ticket4.priority.value)
    print(ticket4.category,ticket4.id,ticket4.created_at)
    print(ticket4.created_at.year)
    print(ticket4.created_at.month)
    print(ticket4.created_at.day)
    print(ticket4.created_at.hour)
    print(ticket4.created_at.minute)
    print(ticket4.created_at.second)

    print(ticket1)

    print(ticket1 == ticket1)
    print(ticket1 == ticket2)
    print(ticket1 is ticket2)
    user1 = User(
        username="vahid",
        full_name="Vahid Tavakoli",
        email="vahid@example.com"
    )
    user2 = User(
        username="majid",
        full_name="majid Tavakoli",
        email="majid@example.com"
    )
    print(user1.username)
    print(user1.full_name)
    print(user1.email)
    print(user1.id)
    print(user2.id)
    print(user1.id == user2.id)
    print(type(user1.id))

    user4 = User(
    username="vahid",
    full_name="Vahid Tavakoli",
    email="vahid@example.com",
    role=UserRole.ADMIN
    )

    user5 = User(
        username="majid",
        full_name="Majid Tavakoli",
        email="majid@example.com",
        role=UserRole.ENGINEER
    )

    user6 = User(
        username="alex",
        full_name="Alex Smith",
        email="alex@example.com"
    )
    print(user4.role.value)
    print(user5.role.value)
    print(user6.role.value)
    try:
        valid_user=User(
            username="  vahid  ",
            full_name=" tavakkkoli",
            email=" vahid@gmail.com "
        )
        print("User created successfully")
        print(valid_user.username)
        print(valid_user.full_name)
        print(valid_user.email)
        print(valid_user.id)
        print(valid_user.role.value)
    except UserValidationError as e:
        print(f"Validation failed: {e}")
    try:
        invalid_user = User(
        username="",
        full_name="Vahid Tavakoli",
        email="vahid@example.com"
    )

        print("TEST FAILED: Invalid username accepted")

    except UserValidationError as e:
        print(type(e))
        print(type(e).__name__)
        print(str(e))
        print(e.args)
        print(f"TEST PASSED: {e}")
    user1.is_active = False

    print(user1.is_active)

    user1.activate()

    print(user1.is_active)

    user7 = User(
    username="alex",
    full_name="Alex Smith",
    email="alex@example.com"
)

    try:
        user7.activate()

    except InvalidUserStatusTransitionError as e:
        print(f"Account operation failed: {e}")

    print(user7.is_active)
if __name__ == "__main__":
    main()
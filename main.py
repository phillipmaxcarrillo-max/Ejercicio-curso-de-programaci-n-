print("Bienvenidos al curso de Programación") 
print("Universidad Nacional Abierta y a Distancia") 
print("Profesor: Yahith Yamid Gutierrez Gomez ")
class SoftwareFJException(Exception): 
    pass
class InvalidClientException(SoftwareFJException):
    pass
class InvalidServiceException(SoftwareFJException):
    pass
class ReservationException(SoftwareFJException):
    pass
class CostCalculationException(SoftwareFJException):
    pass
import logging
logging.basicConfig(filename="logs/system.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("SoftwareFJ")
from abc import ABC
from exceptions import InvalidClientException

class Entity(ABC):
    def __init__(self, id_number):
        self._id_number = id_number
class Client(Entity):
    def __init__(self, id_number, name, email):
        super().__init__(id_number)
        self.name = name
        self.email = email
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if len(value) < 3:
            raise InvalidClientException("Client name too short.")
        self._name = value
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):

        if "@" not in value:
            raise InvalidClientException("Invalid email.")

        self._email = value

    def __str__(self):
        return f"{self.name} ({self.email})"
        
from abc import ABC, abstractmethod
from exceptions import CostCalculationException

class Service(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def calculate_cost(self):
        pass
    @abstractmethod
    def describe(self):
        pass

class RoomReservation(Service):
    def __init__(self, hours):
        super().__init__("Room Reservation")

        self.hours = hours

    def calculate_cost(self, tax=0, discount=0): base = self.hours * 50

        return base + (base * tax) - discount

    def describe(self):
        return "Meeting room reservation service."

class EquipmentRental(Service):

    def __init__(self, days):

        super().__init__("Equipment Rental")

        self.days = days

    def calculate_cost(
        self,
        tax=0,
        discount=0
    ):

        base = self.days * 30

        return base + (base * tax) - discount

    def describe(self):
        return "Equipment rental service."

class SpecializedConsulting(Service):

    def __init__(self, hours):

        super().__init__("Specialized Consulting")

        self.hours = hours

    def calculate_cost(
        self,
        tax=0,
        discount=0
    ):

        base = self.hours * 100

        return base + (base * tax) - discount

    def describe(self):
        return "Professional consulting service."

from exceptions import ReservationException

class Reservation:

    def __init__(
        self,
        client,
        service,
        duration
    ):

        self.client = client
        self.service = service
        self.duration = duration
        self.status = "Pending"

    def confirm(self):

        if self.duration <= 0:

            raise ReservationException(
                "Invalid duration."
            )

        self.status = "Confirmed"

    def cancel(self):
        self.status = "Cancelled"

    def process(self):

        try:

            self.confirm()

        except ReservationException:
            raise ReservationException(
                "Processing failed."
            ) from None

    def __str__(self):

        return (
            f"{self.client} - "
            f"{self.service.name} - "
            f"{self.status}"
        )

from entities import Client
from services import *
from reservations import Reservation
from exceptions import *
from logger_manager import logger

def execute_operation(operation):

    try:

        operation()

    except Exception as error:

        logger.error(error)

        print(
            "Controlled Error:",
            error
        )

    else:

        logger.info(
            "Operation executed successfully."
        )

    finally:

        print(
            "System remains operational.\n"
        )

operations = []
perations.append(
    lambda: print(
        Client("001", "John Smith", "john@email.com")))

operations.append(
    lambda: Client("002", "Jo", "incorrect"))

operations.append(
    lambda: print(
        RoomReservation(
            5
        ).calculate_cost()
    )
)
operations.append(
    lambda: print(
        EquipmentRental(
            3
        ).calculate_cost()
    )
)
operations.append(
    lambda: print(
        SpecializedConsulting(
            2
        ).calculate_cost()
    )
)

operations.append(
    lambda: print(
        RoomReservation(
            5
        ).calculate_cost(
            tax=0.19
        )
    )
)

operations.append(
    lambda: print(
        EquipmentRental(
            10
        ).calculate_cost(
            discount=25
        )
    )
)

def success_reservation():

    client = Client(
        "003",
        "David Brown",
        "david@email.com"
    )

    reservation = Reservation(
        client,
        RoomReservation(4),
        4
    )

    reservation.process()

    print(reservation)

operations.append(
    success_reservation
)


def fail_reservation():

    client = Client(
        "004",
        "Emma White",
        "emma@email.com"
    )

    reservation = Reservation(
        client,
        RoomReservation(2),
        -5
    )

    reservation.process()

operations.append(
    fail_reservation
)


operations.append(
    lambda: Client(
        "005",
        "Michael Green",
        "invalidemail"
    )
)

for operation in operations:
    execute_operation(operation)

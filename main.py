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

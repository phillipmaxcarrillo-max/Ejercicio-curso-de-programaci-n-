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

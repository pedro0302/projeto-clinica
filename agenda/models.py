from django.db import models
from medicos.models import Medico
from clientes.models import Cliente

class Agenda(models.Model):
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data = models.DateField()
    horario = models.TimeField()

    def __str__(self):
        return f"{self.data} - {self.horario} - {self.medico.nome} - {self.cliente.nome}"

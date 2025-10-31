from django.db import models

# Create your models here.
class Tipo(models.Model):
    descricao = models.CharField(max_length=50)
    def __str__(self):
        return self.descricao

class ItensMercadoria(models.Model):
    produto = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    codigo = models.CharField(max_length=50, unique=True)
    tipo = models.ForeignKey(Tipo, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.produto} - {self.tipo} - R${self.preco}"
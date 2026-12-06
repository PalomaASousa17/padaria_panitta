from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.nome



class Pedido(models.Model):

    OPCOES_RECEBIMENTO = [
        ('entrega', 'Entrega em casa'),
        ('retirada', 'Retirada na padaria'),
    ]

    nome_cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    endereco = models.TextField(blank=True)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField()

    tipo_recebimento = models.CharField(
        max_length=10,
        choices=OPCOES_RECEBIMENTO,
        default='retirada'
    )

    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido de {self.nome_cliente}"


from django.shortcuts import render
from .models import Produto, Pedido


def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/inicio.html', {'produtos': produtos})


def fazer_pedido(request):
    produtos = Produto.objects.all()

    if request.method == 'POST':
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        endereco = request.POST.get('endereco', '').strip()
        produto_id = request.POST.get('produto')
        quantidade = request.POST.get('quantidade')
        tipo_recebimento = request.POST.get('tipo_recebimento')

        if tipo_recebimento == 'retirada':
            endereco = ''

        produto = Produto.objects.get(id=produto_id)

        Pedido.objects.create(
            nome_cliente=nome,
            telefone=telefone,
            endereco=endereco,
            produto=produto,
            quantidade=quantidade,
            tipo_recebimento=tipo_recebimento
        )

        return render(request, 'loja/pedido_sucesso.html')

    return render(request, 'loja/fazer_pedido.html', {
        'produtos': produtos
    })


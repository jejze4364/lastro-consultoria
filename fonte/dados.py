"""Dados cadastrais da Lastro Consultoria Financeira.

Preencha com as informações reais. Campos vazios não aparecem no site, e o gerador
lista o que ainda falta. Nunca use dados aproximados.
"""

DADOS = {
    "razao_social": "Lastro Consultoria Financeira Ltda.",
    "cnpj": "",
    "email": "contato@lastroconsultoria.com.br",  # confirme que o domínio e a caixa existem
    "telefone": "",
    "whatsapp": "",            # só números com DDI e DDD, ex.: "5511990000000"
    "endereco": "",
    "cidade": "",
    "atendimento": "Segunda a sexta, das 9h às 18h",
    "linkedin": "",
    "encarregado": "",
    "atualizacao_politicas": "10 de dezembro de 2026",

    # Equipe: inclua só pessoas reais, com formação e registros verdadeiros.
    # ex.: {"nome": "Ana Souza", "cargo": "Sócia", "registro": "Economista, CORECON-SP 12.345",
    #       "bio": "15 anos em controladoria e reestruturação...", "foto": "assets/ana.jpg"}
    "equipe": [],
}

OBRIGATORIOS = ["cnpj", "telefone", "endereco", "cidade"]

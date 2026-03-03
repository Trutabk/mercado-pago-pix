import mercadopago
import os

def criar_pagamento_pix(
    valor,
    descricao,
    email_pagador="cliente@email.com",
    referencia_interna=None,
    access_token=None
):
    """
    Cria um pagamento Pix usando Mercado Pago.

    Args:
        valor (float): Valor da transação.
        descricao (str): Descrição do pagamento.
        email_pagador (str): E-mail do pagador (campo obrigatório na API).
        referencia_interna (str, optional): ID interno para referência (external_reference).
        access_token (str, optional): Token de acesso. Se não fornecido, lê da variável de ambiente MP_ACCESS_TOKEN.

    Returns:
        dict: Dicionário com dados do Pix (qr_code, qr_code_base64, id, etc.) ou None se erro.
    """
    token = access_token or os.getenv("MP_ACCESS_TOKEN")
    if not token:
        raise ValueError("Access token não fornecido. Defina MP_ACCESS_TOKEN ou passe o parâmetro access_token.")

    sdk = mercadopago.SDK(token)

    payment_data = {
        "transaction_amount": float(valor),
        "description": descricao,
        "payment_method_id": "pix",
        "payer": {
            "email": email_pagador
        }
    }

    if referencia_interna:
        payment_data["external_reference"] = str(referencia_interna)

    try:
        response = sdk.payment().create(payment_data)
        if response["status"] in (200, 201):
            payment = response["response"]
            point = payment.get("point_of_interaction", {})
            transaction_data = point.get("transaction_data", {})

            return {
                "id": payment["id"],
                "status": payment["status"],
                "qr_code": transaction_data.get("qr_code"),
                "qr_code_base64": transaction_data.get("qr_code_base64"),
                "ticket_url": transaction_data.get("ticket_url"),
                "external_reference": payment.get("external_reference"),
                "raw": payment  # opcional, para debug
            }
        else:
            print("Erro na resposta da API:", response)
            return None
    except Exception as e:
        print("Exceção ao criar pagamento:", e)
        return None

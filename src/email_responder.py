CATEGORIAS_PALABRAS_CLAVE = {
    "soporte": ["error", "falla", "no funciona", "problema","bug"],
    "facturacion": ["factura", "pago", "cobro", "recibo"],
    "reclamo": ["reclamo", "queja", "molesto", "insatisfecho"],
}

RESPUESTAS = {
    "soporte": "Hola, gracias por reportar el inconveniente. Nuestro equipo de soporte "
               "tecnico revisara tu caso y te contactara en las proximas 24 horas.",
    "facturacion": "Hola, gracias por tu mensaje. Tu consulta sobre facturacion ha sido "
                   "registrada y el area contable te respondera a la brevedad.",
    "reclamo": "Hola, lamentamos los inconvenientes. Hemos registrado tu reclamo y un "
               "asesor se pondra en contacto contigo pronto.",
    "general": "Hola, gracias por escribirnos. Hemos recibido tu mensaje y te "
               "responderemos a la brevedad posible.",
}


def clasificar_correo(asunto, cuerpo):
    texto = f"{asunto} {cuerpo}".lower()
    for categoria, palabras_clave in CATEGORIAS_PALABRAS_CLAVE.items():
        if any(palabra in texto for palabra in palabras_clave):
            return categoria
    return "general"


def responder_correo(asunto, cuerpo):
    categoria = clasificar_correo(asunto, cuerpo)
    return RESPUESTAS[categoria]


if __name__ == "__main__":
    correos_de_prueba = [
        ("Error critico", "El sistema no funciona desde esta manana, aparece un problema al iniciar"),
        ("Consulta de pago", "No he recibido la factura ni el recibo de mi ultimo pago"),
        ("Muy mal servicio", "Estoy insatisfecho, quiero poner un reclamo formal"),
        ("Saludos", "Buenas tardes, queria saber el horario de atencion"),
        ("Hola", "Solo queria saludar, no tengo ninguna consulta puntual"),
    ]

    for asunto, cuerpo in correos_de_prueba:
        print("----------------------------------------")
        print(f"Asunto:    {asunto}")
        print(f"Cuerpo:    {cuerpo}")
        print(f"Categoria: {clasificar_correo(asunto, cuerpo)}")
        print(f"Respuesta: {responder_correo(asunto, cuerpo)}")

def compute_cart_price(cart_items: list) -> dict:
    bttf_list = []
    other_list = []

    for item in cart_items:
        clean_item = item.strip()
        if not clean_item:
            continue

        # Normalisation : on retire tous les espaces et on passe en minuscules
        normalized = clean_item.lower().replace(" ", "")

        # Détection "like %backtothefutureX%"
        if "backtothefuture1" in normalized:
            bttf_list.append("Back to the Future 1")
        elif "backtothefuture2" in normalized:
            bttf_list.append("Back to the Future 2")
        elif "backtothefuture3" in normalized:
            bttf_list.append("Back to the Future 3")
        else:
            other_list.append(clean_item)

    # Calcul de la réduction (15 € le film de base)
    unique_volumes = set(bttf_list)
    cardinal_unique = len(unique_volumes)

    if cardinal_unique == 3:
        discount_rate = 0.20
    elif cardinal_unique == 2:
        discount_rate = 0.10
    else:
        discount_rate = 0.00

    bttf_raw_subtotal = len(bttf_list) * 15.0
    bttf_discount_val = bttf_raw_subtotal * discount_rate
    bttf_final_subtotal = bttf_raw_subtotal - bttf_discount_val

    # Tous les autres films sont à 20 €
    other_subtotal = len(other_list) * 20.0

    grand_total = bttf_final_subtotal + other_subtotal

    return {
        "total_price": round(float(grand_total), 2),
        "discount_amount": round(bttf_discount_val, 2),
        "bttf_count": len(bttf_list),
        "other_count": len(other_list)
    }
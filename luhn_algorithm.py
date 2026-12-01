def verify_card_number(card_number):
    card_number = card_number.replace("-", "").replace(" ", "")
    total = 0
    for i, e in enumerate(card_number[::-1]):
        digit = int(e)
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit

    if total % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"


if __name__ == "__main__":
    print(verify_card_number("453914889"))

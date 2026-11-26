def currency_converter(amount, currency, exchange):
    rates = {
        ("USD", "KRW"): 1342.46,
        ("USD", "MNT"): 3603.00,
        ("USD", "JPY"): 159.45,
        ("USD", "CNY"): 6.66,
        ("KRW", "JPY"): 0.12,
        ("KRW", "CNY"): 0.0050,
        ("KRW", "USD"): 0.00074,
        ("KRW", "MNT"): 2.56,
        ("MNT", "JPY"): 0.0441,
        ("MNT", "CNY"): 0.001845,
        ("MNT", "USD"): 0.000277,
        ("MNT", "KRW"): 0.372534,
        ("JPY", "KRW"): 8.43,
        ("JPY", "MNT"): 22.67,
        ("JPY", "CNY"): 0.042,
        ("JPY", "USD"): 0.0063,
        ("CNY", "KRW"): 201.52,
        ("CNY", "USD"): 0.15,
        ("CNY", "MNT"): 542.15,
        ("CNY", "JPY"): 23.92,
    }

    currency = currency.strip().upper()
    exchange = exchange.strip().upper()

    if currency == exchange:
        return float(amount)

    key = (currency, exchange)
    if key in rates:
        return amount * rates[key]
    return None


def main():
    while True:
        try:
            amount = float(input("Мөнгөн дүнгээ оруулна уу?: "))
            if amount < 0:
                print("Эерэг тоо оруулна уу.")
                continue
        except ValueError:
            print("Зөв тоон утга оруулна уу.")
            continue

        currency = input("Валютаа сонгоно уу (USD, KRW, MNT, JPY, CNY): ").strip().upper()
        exchange = input("Хөрвүүлэх валютаа сонгоно уу (USD, KRW, MNT, JPY, CNY): ").strip().upper()

        result = currency_converter(amount, currency, exchange)

        if result is not None:
            print(f"{amount:,.2f} {currency} = {result:,.2f} {exchange}")
        else:
            print("Буруу валютын хос оруулсан байна.")

        again = input("Дахин хөрвүүлэх үү? (y/n): ").strip().lower()
        if again != "y":
            break


main()
def wczytaj_liczbe(komunikat):
	while True:
		try:
			return int(input(komunikat))
		except ValueError:
			print("Podaj prawidłową liczbę całkowitą.")


def nwd(a, b):
	a, b = abs(a), abs(b)
	while b:
		a, b = b, a % b
	return a


def main():
	print("Obliczanie NWD i NWW")
	print("1. Największy wspólny dzielnik (NWD)")
	print("2. Najmniejsza wspólna wielokrotność (NWW)")

	while True:
		wybor = input("Wybierz działanie (1 lub 2): ").strip()
		if wybor in ("1", "2"):
			break
		print("Wybierz 1 albo 2.")

	a = wczytaj_liczbe("Podaj pierwszą liczbę: ")
	b = wczytaj_liczbe("Podaj drugą liczbę: ")

	if wybor == "1":
		wynik = nwd(a, b)
		print(f"NWD({a}, {b}) = {wynik}")
	else:
		wynik = 0 if a == 0 or b == 0 else abs(a * b) // nwd(a, b)
		print(f"NWW({a}, {b}) = {wynik}")


if __name__ == "__main__":
	main()

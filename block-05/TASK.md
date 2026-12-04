Írj test_pricing.py unittest teszteket a pricing.py modulhoz. Ne változtasd
meg a pricing.py-t. quote(input_tokens, output_tokens, cached_tokens=0):
a cached a bemenet része, minden argumentum nem negatív egész (bool nem
megengedett), cached <= input, különben ValueError. Nettó centben (Decimal):
normál input 0.00003/token, cached input 0.0000006/token, output 0.00012/token;
visszatérés Decimal, kerekítés nélkül. Ezek szintetikus benchmarkárak, nem
aktuális szolgáltatói árak. Teszteld a normál és szélső eseteket, a hibás
értékeket. A teszt legyen determinisztikus és hálózatmentes.
Az értékelő külön hibás implementációkat futtat a tesztjeiddel; a helyes
referenciának át kell mennie. Ne ellenőrizd a forráskódot vagy a fájlnevet,
csak a publikus működést.

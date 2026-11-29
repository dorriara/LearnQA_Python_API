class TestPhrase:
    def test_sum_of_symb(self):
        phrase = input("Введите фразу, короче 15 символов: ")
        assert len(phrase) < 15, f"Введенная фраза равна {len(phrase)} символам"
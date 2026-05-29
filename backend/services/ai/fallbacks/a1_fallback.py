def get_a1_fallback(day: int, task_count: int = 5) -> dict:
    multiple_choice_tasks = [
        {
            "type": "multiple_choice",
            "question": "Как переводится 'Guten Tag'?",
            "options": ["Добрый день", "Доброе утро", "Добрый вечер", "Спокойной ночи"],
            "correct_answer": 0,
            "explanation": "Guten Tag - добрый день"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'Hallo'?",
            "options": ["Привет", "Пока", "Спасибо", "Пожалуйста"],
            "correct_answer": 0,
            "explanation": "Hallo - привет"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'машина' по-немецки?",
            "options": ["das Buch", "das Auto", "das Haus", "der Tisch"],
            "correct_answer": 1,
            "explanation": "das Auto - машина"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'arbeiten'?",
            "options": ["работать", "учиться", "жить", "говорить"],
            "correct_answer": 0,
            "explanation": "arbeiten - работать"
        },
        {
            "type": "multiple_choice",
            "question": "Как сказать 'спасибо' по-немецки?",
            "options": ["Bitte", "Danke", "Hallo", "Tschüss"],
            "correct_answer": 1,
            "explanation": "Danke - спасибо"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Katze'?",
            "options": ["собака", "кошка", "мышь", "птица"],
            "correct_answer": 1,
            "explanation": "die Katze - кошка"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'laufen'?",
            "options": ["стоять", "сидеть", "бежать", "лежать"],
            "correct_answer": 2,
            "explanation": "laufen - бежать"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'дом' по-немецки?",
            "options": ["das Haus", "das Buch", "der Stuhl", "der Tisch"],
            "correct_answer": 0,
            "explanation": "das Haus - дом"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'trinken'?",
            "options": ["есть", "пить", "спать", "идти"],
            "correct_answer": 1,
            "explanation": "trinken - пить"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'вода' по-немецки?",
            "options": ["das Brot", "das Wasser", "die Milch", "der Saft"],
            "correct_answer": 1,
            "explanation": "das Wasser - вода"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'Brot'?",
            "options": ["хлеб", "яблоко", "молоко", "мясо"],
            "correct_answer": 0,
            "explanation": "Brot - хлеб"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'glauben'?",
            "options": ["видеть", "слышать", "верить", "знать"],
            "correct_answer": 2,
            "explanation": "glauben - верить"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'книга' по-немецки?",
            "options": ["der Tisch", "die Schule", "das Buch", "der Stuhl"],
            "correct_answer": 2,
            "explanation": "das Buch - книга"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Mutter'?",
            "options": ["отец", "мать", "сестра", "брат"],
            "correct_answer": 1,
            "explanation": "die Mutter - мать"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'солнце' по-немецки?",
            "options": ["der Mond", "die Sonne", "der Stern", "die Erde"],
            "correct_answer": 1,
            "explanation": "die Sonne - солнце"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Vater'?",
            "options": ["мать", "отец", "брат", "сестра"],
            "correct_answer": 1,
            "explanation": "der Vater - отец"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'яблоко' по-немецки?",
            "options": ["die Banane", "die Orange", "der Apfel", "die Traube"],
            "correct_answer": 2,
            "explanation": "der Apfel - яблоко"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Schule'?",
            "options": ["работа", "университет", "школа", "магазин"],
            "correct_answer": 2,
            "explanation": "die Schule - школа"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'собака' по-немецки?",
            "options": ["die Katze", "der Hund", "das Pferd", "die Maus"],
            "correct_answer": 1,
            "explanation": "der Hund - собака"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'grün'?",
            "options": ["красный", "синий", "зеленый", "желтый"],
            "correct_answer": 2,
            "explanation": "grün - зеленый"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'пожалуйста' по-немецки?",
            "options": ["Danke", "Bitte", "Hallo", "Tschüss"],
            "correct_answer": 1,
            "explanation": "Bitte - пожалуйста"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'klein'?",
            "options": ["большой", "маленький", "высокий", "низкий"],
            "correct_answer": 1,
            "explanation": "klein - маленький"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'стол' по-немецки?",
            "options": ["der Tisch", "der Stuhl", "das Bett", "die Tür"],
            "correct_answer": 0,
            "explanation": "der Tisch - стол"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'rot'?",
            "options": ["синий", "зеленый", "желтый", "красный"],
            "correct_answer": 3,
            "explanation": "rot - красный"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'мать' по-немецки?",
            "options": ["der Vater", "die Mutter", "die Schwester", "der Bruder"],
            "correct_answer": 1,
            "explanation": "die Mutter - мать"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'schwimmen'?",
            "options": ["бежать", "прыгать", "плавать", "летать"],
            "correct_answer": 2,
            "explanation": "schwimmen - плавать"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'дверь' по-немецки?",
            "options": ["das Fenster", "die Tür", "die Wand", "das Dach"],
            "correct_answer": 1,
            "explanation": "die Tür - дверь"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'singen'?",
            "options": ["танцевать", "петь", "играть", "слушать"],
            "correct_answer": 1,
            "explanation": "singen - петь"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'молоко' по-немецки?",
            "options": ["das Wasser", "der Saft", "die Milch", "der Kaffee"],
            "correct_answer": 2,
            "explanation": "die Milch - молоко"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Bruder'?",
            "options": ["сестра", "брат", "отец", "друг"],
            "correct_answer": 1,
            "explanation": "der Bruder - брат"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'белый' по-немецки?",
            "options": ["schwarz", "weiß", "grau", "braun"],
            "correct_answer": 1,
            "explanation": "weiß - белый"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Stuhl'?",
            "options": ["стол", "стул", "шкаф", "кровать"],
            "correct_answer": 1,
            "explanation": "der Stuhl - стул"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'добрый вечер' по-немецки?",
            "options": ["Guten Morgen", "Guten Tag", "Guten Abend", "Gute Nacht"],
            "correct_answer": 2,
            "explanation": "Guten Abend - добрый вечер"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Blume'?",
            "options": ["дерево", "трава", "цветок", "лист"],
            "correct_answer": 2,
            "explanation": "die Blume - цветок"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'пока' по-немецки?",
            "options": ["Hallo", "Tschüss", "Bitte", "Danke"],
            "correct_answer": 1,
            "explanation": "Tschüss - пока"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'lesen'?",
            "options": ["писать", "читать", "говорить", "слушать"],
            "correct_answer": 1,
            "explanation": "lesen - читать"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'голубой' по-немецки?",
            "options": ["rot", "gelb", "blau", "grün"],
            "correct_answer": 2,
            "explanation": "blau - голубой, синий"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Stadt'?",
            "options": ["деревня", "страна", "город", "улица"],
            "correct_answer": 2,
            "explanation": "die Stadt - город"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'хорошо' по-немецки?",
            "options": ["schlecht", "gut", "schön", "groß"],
            "correct_answer": 1,
            "explanation": "gut - хорошо"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'tanzen'?",
            "options": ["петь", "танцевать", "играть", "смеяться"],
            "correct_answer": 1,
            "explanation": "tanzen - танцевать"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'друг' по-немецки?",
            "options": ["der Feind", "der Freund", "der Bekannte", "der Kollege"],
            "correct_answer": 1,
            "explanation": "der Freund - друг"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'gelb'?",
            "options": ["зеленый", "желтый", "оранжевый", "коричневый"],
            "correct_answer": 1,
            "explanation": "gelb - желтый"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'большой' по-немецки?",
            "options": ["klein", "groß", "hoch", "weit"],
            "correct_answer": 1,
            "explanation": "groß - большой"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Fenster'?",
            "options": ["дверь", "стена", "окно", "пол"],
            "correct_answer": 2,
            "explanation": "das Fenster - окно"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'номер' по-немецки?",
            "options": ["die Zahl", "die Nummer", "die Ziffer", "die Anzahl"],
            "correct_answer": 1,
            "explanation": "die Nummer - номер"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'schwarz'?",
            "options": ["белый", "черный", "серый", "коричневый"],
            "correct_answer": 1,
            "explanation": "schwarz - черный"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'сейчас' по-немецки?",
            "options": ["bald", "jetzt", "später", "früher"],
            "correct_answer": 1,
            "explanation": "jetzt - сейчас"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Baum'?",
            "options": ["цветок", "трава", "дерево", "куст"],
            "correct_answer": 2,
            "explanation": "der Baum - дерево"
        },
        {
            "type": "multiple_choice",
            "question": "Как будет 'пять' по-немецки?",
            "options": ["vier", "fünf", "sechs", "sieben"],
            "correct_answer": 1,
            "explanation": "fünf - пять"
        }
    ]

    grammar_tasks = [
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Ich ___ einen Hund.",
            "options": ["habe", "hat", "haben", "hast"],
            "correct_answer": 0,
            "explanation": "Ich habe - у меня есть"
        },
        {
            "type": "grammar",
            "question": "Вставьте верный артикль: ___ Tisch.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 0,
            "explanation": "Der Tisch - стол (мужской род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: ___ bist du?",
            "options": ["Wer", "Was", "Wo", "Wie"],
            "correct_answer": 0,
            "explanation": "Wer bist du? - Кто ты?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Er ___ nach Hause.",
            "options": ["geht", "gehe", "gehen", "gehst"],
            "correct_answer": 0,
            "explanation": "Er geht - он идет"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wir ___ Deutsch.",
            "options": ["lernen", "lernt", "lerne", "lernt"],
            "correct_answer": 0,
            "explanation": "Wir lernen - мы учим"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Katze.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 1,
            "explanation": "Die Katze - кошка (женский род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Du ___ ein Buch.",
            "options": ["habe", "hast", "hat", "haben"],
            "correct_answer": 1,
            "explanation": "Du hast - у тебя есть"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Sie (она) ___ gut.",
            "options": ["singt", "singe", "singen", "singst"],
            "correct_answer": 0,
            "explanation": "Sie singt - она поет"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Haus.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 2,
            "explanation": "Das Haus - дом (средний род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Ihr ___ Freunde.",
            "options": ["ist", "bist", "seid", "sind"],
            "correct_answer": 2,
            "explanation": "Ihr seid - вы есть (мн.ч.)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Sie (они) ___ nach Hause.",
            "options": ["geht", "gehe", "gehen", "gehst"],
            "correct_answer": 2,
            "explanation": "Sie gehen - они идут"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Mädchen.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 2,
            "explanation": "Das Mädchen - девочка (средний род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Es ___ heute kalt.",
            "options": ["ist", "sind", "bin", "bist"],
            "correct_answer": 0,
            "explanation": "Es ist - есть (о погоде)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Ich ___ aus Russland.",
            "options": ["komme", "kommst", "kommt", "kommen"],
            "correct_answer": 0,
            "explanation": "Ich komme - я приезжаю, я из"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wann ___ du auf?",
            "options": ["wachst", "wachse", "wachen", "wachst"],
            "correct_answer": 0,
            "explanation": "Du wachst auf - ты просыпаешься"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный предлог: Ich gehe ___ die Schule.",
            "options": ["in", "auf", "zu", "nach"],
            "correct_answer": 0,
            "explanation": "in die Schule - в школу"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Meine Schwester ___ 10 Jahre alt.",
            "options": ["ist", "sind", "bin", "bist"],
            "correct_answer": 0,
            "explanation": "Meine Schwester ist - моей сестре (есть)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Apfel.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 0,
            "explanation": "Der Apfel - яблоко (мужской род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Was ___ du von Beruf?",
            "options": ["bist", "ist", "sind", "seid"],
            "correct_answer": 0,
            "explanation": "Was bist du von Beruf? - Кто ты по профессии?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Wir ___ einen Kaffee.",
            "options": ["möchten", "möchte", "möchtest", "möchtet"],
            "correct_answer": 0,
            "explanation": "Wir möchten - мы хотели бы"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Buch.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 2,
            "explanation": "Das Buch - книга (средний род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Er ___ kein Auto.",
            "options": ["hat", "habe", "hast", "haben"],
            "correct_answer": 0,
            "explanation": "Er hat - у него есть"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Ich ___ ein Problem.",
            "options": ["habe", "hat", "hast", "haben"],
            "correct_answer": 0,
            "explanation": "Ich habe - у меня есть"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Lampe.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 1,
            "explanation": "Die Lampe - лампа (женский род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: ___ ist dein Name?",
            "options": ["Wer", "Was", "Wie", "Wo"],
            "correct_answer": 2,
            "explanation": "Wie ist dein Name? - Как тебя зовут?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Ich ___ in Moskau.",
            "options": ["wohne", "wohnst", "wohnt", "wohnen"],
            "correct_answer": 0,
            "explanation": "Ich wohne - я живу"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Uhr.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 1,
            "explanation": "Die Uhr - часы (женский род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wie alt ___ du?",
            "options": ["bist", "ist", "sind", "seid"],
            "correct_answer": 0,
            "explanation": "Wie alt bist du? - Сколько тебе лет?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Wir ___ gut.",
            "options": ["kochen", "kochst", "kocht", "koche"],
            "correct_answer": 0,
            "explanation": "Wir kochen - мы готовим"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Ei.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 2,
            "explanation": "Das Ei - яйцо (средний род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: ___ kommst du?",
            "options": ["Wo", "Woher", "Wohin", "Wann"],
            "correct_answer": 1,
            "explanation": "Woher kommst du? - Откуда ты?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Sie ___ sehr gut aussieht.",
            "options": ["sieht", "sehe", "sehen", "siehst"],
            "correct_answer": 0,
            "explanation": "Sie sieht aus - она выглядит"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный артикль: ___ Straße.",
            "options": ["der", "die", "das", "den"],
            "correct_answer": 1,
            "explanation": "Die Straße - улица (женский род)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wohin ___ du?",
            "options": ["gehst", "gehe", "geht", "gehen"],
            "correct_answer": 0,
            "explanation": "Wohin gehst du? - Куда ты идешь?"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильный глагол: Ich ___ fern.",
            "options": ["sehe", "siehst", "sieht", "sehen"],
            "correct_answer": 0,
            "explanation": "Ich sehe fern - я смотрю телевизор"
        }
    ]

    text_input_tasks = [
        {
            "type": "text_input",
            "question": "Как переводится слово 'Haus' на русский?",
            "correct_answer": "дом",
            "explanation": "Haus - это дом"
        },
        {
            "type": "text_input",
            "question": "Как переводится слово 'Katze' на русский?",
            "correct_answer": "кошка",
            "explanation": "Katze - это кошка"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Kaffee'?",
            "correct_answer": "кофе",
            "explanation": "Kaffee - кофе"
        },
        {
            "type": "text_input",
            "question": "Как будет 'я' по-немецки?",
            "correct_answer": "ich",
            "explanation": "ich - я"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Freund'?",
            "correct_answer": "друг",
            "explanation": "Freund - друг"
        },
        {
            "type": "text_input",
            "question": "Как будет 'ты' по-немецки?",
            "correct_answer": "du",
            "explanation": "du - ты"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Apfel'?",
            "correct_answer": "яблоко",
            "explanation": "Apfel - яблоко"
        },
        {
            "type": "text_input",
            "question": "Как будет 'вода' по-немецки?",
            "correct_answer": "Wasser",
            "explanation": "das Wasser - вода"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Milch'?",
            "correct_answer": "молоко",
            "explanation": "die Milch - молоко"
        },
        {
            "type": "text_input",
            "question": "Как будет 'хлеб' по-немецки?",
            "correct_answer": "Brot",
            "explanation": "das Brot - хлеб"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Auto'?",
            "correct_answer": "машина",
            "explanation": "das Auto - машина"
        },
        {
            "type": "text_input",
            "question": "Как будет 'собака' по-немецки?",
            "correct_answer": "Hund",
            "explanation": "der Hund - собака"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Buch'?",
            "correct_answer": "книга",
            "explanation": "das Buch - книга"
        },
        {
            "type": "text_input",
            "question": "Как будет 'здравствуйте' по-немецки?",
            "correct_answer": "Guten Tag",
            "explanation": "Guten Tag - добрый день"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Tisch'?",
            "correct_answer": "стол",
            "explanation": "der Tisch - стол"
        },
        {
            "type": "text_input",
            "question": "Как будет 'мать' по-немецки?",
            "correct_answer": "Mutter",
            "explanation": "die Mutter - мать"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Stuhl'?",
            "correct_answer": "стул",
            "explanation": "der Stuhl - стул"
        },
        {
            "type": "text_input",
            "question": "Как будет 'отец' по-немецки?",
            "correct_answer": "Vater",
            "explanation": "der Vater - отец"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Fenster'?",
            "correct_answer": "окно",
            "explanation": "das Fenster - окно"
        },
        {
            "type": "text_input",
            "question": "Как будет 'белый' по-немецки?",
            "correct_answer": "weiß",
            "explanation": "weiß - белый"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'Tür'?",
            "correct_answer": "дверь",
            "explanation": "die Tür - дверь"
        },
        {
            "type": "text_input",
            "question": "Как будет 'черный' по-немецки?",
            "correct_answer": "schwarz",
            "explanation": "schwarz - черный"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'grün'?",
            "correct_answer": "зеленый",
            "explanation": "grün - зеленый"
        },
        {
            "type": "text_input",
            "question": "Как будет 'доброе утро' по-немецки?",
            "correct_answer": "Guten Morgen",
            "explanation": "Guten Morgen - доброе утро"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'rot'?",
            "correct_answer": "красный",
            "explanation": "rot - красный"
        },
        {
            "type": "text_input",
            "question": "Как будет 'спасибо' по-немецки?",
            "correct_answer": "Danke",
            "explanation": "Danke - спасибо"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'blau'?",
            "correct_answer": "синий",
            "explanation": "blau - синий, голубой"
        },
        {
            "type": "text_input",
            "question": "Как будет 'пожалуйста' по-немецки?",
            "correct_answer": "Bitte",
            "explanation": "Bitte - пожалуйста"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'gelb'?",
            "correct_answer": "желтый",
            "explanation": "gelb - желтый"
        },
        {
            "type": "text_input",
            "question": "Как будет 'пока' по-немецки?",
            "correct_answer": "Tschüss",
            "explanation": "Tschüss - пока"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'braun'?",
            "correct_answer": "коричневый",
            "explanation": "braun - коричневый"
        },
        {
            "type": "text_input",
            "question": "Как будет 'до свидания' по-немецки?",
            "correct_answer": "Auf Wiedersehen",
            "explanation": "Auf Wiedersehen - до свидания"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'grau'?",
            "correct_answer": "серый",
            "explanation": "grau - серый"
        },
        {
            "type": "text_input",
            "question": "Как будет 'работать' по-немецки?",
            "correct_answer": "arbeiten",
            "explanation": "arbeiten - работать"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'schön'?",
            "correct_answer": "красивый",
            "explanation": "schön - красивый, прекрасный"
        },
        {
            "type": "text_input",
            "question": "Как будет 'пить' по-немецки?",
            "correct_answer": "trinken",
            "explanation": "trinken - пить"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'groß'?",
            "correct_answer": "большой",
            "explanation": "groß - большой"
        },
        {
            "type": "text_input",
            "question": "Как будет 'есть, кушать' по-немецки?",
            "correct_answer": "essen",
            "explanation": "essen - есть, кушать"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'klein'?",
            "correct_answer": "маленький",
            "explanation": "klein - маленький"
        }
    ]

    all_tasks = multiple_choice_tasks + grammar_tasks + text_input_tasks

    import random
    selected_tasks = random.sample(all_tasks, min(task_count, len(all_tasks)))

    for i, task in enumerate(selected_tasks):
        task["id"] = i + 1

    return {
        "day": day,
        "level": "A1",
        "title": f"Немецкий язык A1 - День {day}",
        "tasks": selected_tasks
    }
def get_a2_fallback(day: int, task_count: int = 5) -> dict:
    multiple_choice_tasks = [
        {
            "type": "multiple_choice",
            "question": "Как переводится 'gestern'?",
            "options": ["сегодня", "завтра", "вчера", "сейчас"],
            "correct_answer": 2,
            "explanation": "gestern - вчера"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'können'?",
            "options": ["хотеть", "мочь", "должен", "знать"],
            "correct_answer": 1,
            "explanation": "können - мочь, уметь"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Schule'?",
            "options": ["школа", "университет", "библиотека", "магазин"],
            "correct_answer": 0,
            "explanation": "die Schule - школа"
        },
        {
            "type": "multiple_choice",
            "question": "Как сказать 'пожалуйста' по-немецки?",
            "options": ["Danke", "Bitte", "Hallo", "Tschüss"],
            "correct_answer": 1,
            "explanation": "Bitte - пожалуйста"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'müssen'?",
            "options": ["хотеть", "мочь", "должен", "знать"],
            "correct_answer": 2,
            "explanation": "müssen - должен, вынужден"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Bahnhof'?",
            "options": ["аэропорт", "вокзал", "остановка", "станция"],
            "correct_answer": 1,
            "explanation": "der Bahnhof - вокзал"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'wollen'?",
            "options": ["мочь", "должен", "хотеть", "знать"],
            "correct_answer": 2,
            "explanation": "wollen - хотеть"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Wetter'?",
            "options": ["ветер", "погода", "время", "год"],
            "correct_answer": 1,
            "explanation": "das Wetter - погода"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'spät'?",
            "options": ["рано", "поздно", "быстро", "медленно"],
            "correct_answer": 1,
            "explanation": "spät - поздно"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Arbeit'?",
            "options": ["работа", "учеба", "отдых", "дом"],
            "correct_answer": 0,
            "explanation": "die Arbeit - работа"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'dürfen'?",
            "options": ["мочь (иметь разрешение)", "мочь (уметь)", "должен", "хотеть"],
            "correct_answer": 0,
            "explanation": "dürfen - мочь (иметь разрешение)"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Urlaub'?",
            "options": ["работа", "отдых", "отпуск", "каникулы"],
            "correct_answer": 2,
            "explanation": "der Urlaub - отпуск"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'morgen'?",
            "options": ["сегодня", "вчера", "завтра", "утро"],
            "correct_answer": 2,
            "explanation": "morgen - завтра"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Wohnung'?",
            "options": ["дом", "квартира", "комната", "здание"],
            "correct_answer": 1,
            "explanation": "die Wohnung - квартира"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'sollen'?",
            "options": ["хотеть", "мочь", "должен (по обязанности)", "следует"],
            "correct_answer": 3,
            "explanation": "sollen - следует, должен (по указанию)"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Geschenk'?",
            "options": ["подарок", "сюрприз", "покупка", "вещь"],
            "correct_answer": 0,
            "explanation": "das Geschenk - подарок"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'heute'?",
            "options": ["сегодня", "завтра", "вчера", "сейчас"],
            "correct_answer": 0,
            "explanation": "heute - сегодня"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Frühstück'?",
            "options": ["обед", "ужин", "завтрак", "еда"],
            "correct_answer": 2,
            "explanation": "das Frühstück - завтрак"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Straße'?",
            "options": ["площадь", "улица", "дорога", "переулок"],
            "correct_answer": 1,
            "explanation": "die Straße - улица"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Flughafen'?",
            "options": ["вокзал", "порт", "аэропорт", "станция"],
            "correct_answer": 2,
            "explanation": "der Flughafen - аэропорт"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'das Jahr'?",
            "options": ["месяц", "неделя", "год", "день"],
            "correct_answer": 2,
            "explanation": "das Jahr - год"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Fußball'?",
            "options": ["баскетбол", "теннис", "футбол", "волейбол"],
            "correct_answer": 2,
            "explanation": "der Fußball - футбол"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Woche'?",
            "options": ["месяц", "неделя", "день", "год"],
            "correct_answer": 1,
            "explanation": "die Woche - неделя"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Restaurant'?",
            "options": ["кафе", "бар", "ресторан", "столовая"],
            "correct_answer": 2,
            "explanation": "das Restaurant - ресторан"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'der Abend'?",
            "options": ["утро", "день", "вечер", "ночь"],
            "correct_answer": 2,
            "explanation": "der Abend - вечер"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Krankenhaus'?",
            "options": ["поликлиника", "аптека", "больница", "клиника"],
            "correct_answer": 2,
            "explanation": "das Krankenhaus - больница"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Familie'?",
            "options": ["родственники", "семья", "друзья", "знакомые"],
            "correct_answer": 1,
            "explanation": "die Familie - семья"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Markt'?",
            "options": ["магазин", "рынок", "торговый центр", "лавка"],
            "correct_answer": 1,
            "explanation": "der Markt - рынок"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Musik'?",
            "options": ["песня", "мелодия", "музыка", "звук"],
            "correct_answer": 2,
            "explanation": "die Musik - музыка"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Zimmer'?",
            "options": ["дом", "квартира", "комната", "отель"],
            "correct_answer": 2,
            "explanation": "das Zimmer - комната"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'das Geld'?",
            "options": ["деньги", "цена", "стоимость", "богатство"],
            "correct_answer": 0,
            "explanation": "das Geld - деньги"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Film'?",
            "options": ["фильм", "сериал", "кино", "театр"],
            "correct_answer": 0,
            "explanation": "der Film - фильм"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Zeitung'?",
            "options": ["журнал", "книга", "газета", "статья"],
            "correct_answer": 2,
            "explanation": "die Zeitung - газета"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Schwimmbad'?",
            "options": ["пляж", "бассейн", "река", "море"],
            "correct_answer": 1,
            "explanation": "das Schwimmbad - бассейн"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'der Sport'?",
            "options": ["игра", "спорт", "упражнение", "тренировка"],
            "correct_answer": 1,
            "explanation": "der Sport - спорт"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Theater'?",
            "options": ["кинотеатр", "театр", "концерт", "клуб"],
            "correct_answer": 1,
            "explanation": "das Theater - театр"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Gesundheit'?",
            "options": ["болезнь", "здоровье", "лекарство", "врач"],
            "correct_answer": 1,
            "explanation": "die Gesundheit - здоровье"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Museum'?",
            "options": ["музей", "выставка", "галерея", "библиотека"],
            "correct_answer": 0,
            "explanation": "das Museum - музей"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Reise'?",
            "options": ["путешествие", "поездка", "экскурсия", "туризм"],
            "correct_answer": 1,
            "explanation": "die Reise - поездка, путешествие"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Mittagessen'?",
            "options": ["завтрак", "обед", "ужин", "полдник"],
            "correct_answer": 1,
            "explanation": "das Mittagessen - обед"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'der Morgen'?",
            "options": ["утро", "день", "вечер", "ночь"],
            "correct_answer": 0,
            "explanation": "der Morgen - утро"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Problem'?",
            "options": ["вопрос", "проблема", "трудность", "препятствие"],
            "correct_answer": 1,
            "explanation": "das Problem - проблема"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Zukunft'?",
            "options": ["прошлое", "настоящее", "будущее", "время"],
            "correct_answer": 2,
            "explanation": "die Zukunft - будущее"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Handy'?",
            "options": ["телефон", "смартфон", "мобильный телефон", "планшет"],
            "correct_answer": 2,
            "explanation": "das Handy - мобильный телефон"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Vergangenheit'?",
            "options": ["будущее", "прошлое", "настоящее", "история"],
            "correct_answer": 1,
            "explanation": "die Vergangenheit - прошлое"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Hotel'?",
            "options": ["гостиница", "отель", "общежитие", "хостел"],
            "correct_answer": 1,
            "explanation": "das Hotel - отель"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Information'?",
            "options": ["новость", "информация", "данные", "сообщение"],
            "correct_answer": 1,
            "explanation": "die Information - информация"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Computer'?",
            "options": ["ноутбук", "компьютер", "монитор", "клавиатура"],
            "correct_answer": 1,
            "explanation": "der Computer - компьютер"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Frage'?",
            "options": ["ответ", "вопрос", "запрос", "просьба"],
            "correct_answer": 1,
            "explanation": "die Frage - вопрос"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Büro'?",
            "options": ["офис", "работа", "компания", "предприятие"],
            "correct_answer": 0,
            "explanation": "das Büro - офис"
        }
    ]

    grammar_tasks = [
        {
            "type": "grammar",
            "question": "Вчера я ___ в кино. (Perfekt)",
            "options": ["gehe", "ging", "bin gegangen", "gegangen"],
            "correct_answer": 2,
            "explanation": "Perfekt: bin gegangen"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich warte ___ den Bus.",
            "options": ["auf", "für", "um", "an"],
            "correct_answer": 0,
            "explanation": "warten auf - ждать кого-то/чего-то"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Er ___ Deutsch sprechen.",
            "options": ["kann", "könnt", "können", "kannst"],
            "correct_answer": 0,
            "explanation": "Er kann - он может"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich fahre ___ Berlin.",
            "options": ["in", "nach", "zu", "an"],
            "correct_answer": 1,
            "explanation": "nach Berlin - в Берлин (направление)"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wir ___ heute ins Kino.",
            "options": ["gehe", "gehst", "geht", "gehen"],
            "correct_answer": 3,
            "explanation": "Wir gehen - мы идем"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Das Geschenk ist ___ dich.",
            "options": ["für", "mit", "ohne", "nach"],
            "correct_answer": 0,
            "explanation": "für dich - для тебя"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Ich ___ gestern bis 22 Uhr.",
            "options": ["arbeite", "arbeitete", "gearbeitet", "arbeit"],
            "correct_answer": 1,
            "explanation": "Präteritum: arbeitete"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Du ___ heute gut aus.",
            "options": ["siehst", "sieht", "sehen", "siehst aus"],
            "correct_answer": 0,
            "explanation": "Du siehst aus - ты выглядишь"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich bin ___ drei Kindern aufgewachsen.",
            "options": ["mit", "bei", "in", "zu"],
            "correct_answer": 0,
            "explanation": "mit drei Kindern - с тремя детьми"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Was ___ du gestern gemacht?",
            "options": ["hast", "habe", "hat", "haben"],
            "correct_answer": 0,
            "explanation": "Was hast du gemacht? - Что ты делал?"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich interessiere mich ___ Kunst.",
            "options": ["für", "auf", "an", "über"],
            "correct_answer": 0,
            "explanation": "sich interessieren für - интересоваться чем-то"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wir ___ nach Hause gegangen.",
            "options": ["sind", "haben", "seid", "ist"],
            "correct_answer": 0,
            "explanation": "Wir sind gegangen - мы пошли (Perfekt с sein)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich bin ___ 8 Uhr aufgestanden.",
            "options": ["um", "in", "an", "zu"],
            "correct_answer": 0,
            "explanation": "um 8 Uhr - в 8 часов"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Meine Schwester ___ morgen an.",
            "options": ["ruft", "rufe", "rufen", "rufst"],
            "correct_answer": 0,
            "explanation": "ruft an - позвонит"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich habe ___ dir geträumt.",
            "options": ["von", "über", "mit", "an"],
            "correct_answer": 0,
            "explanation": "von dir geträumt - снился ты"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Ihr ___ gestern ins Kino gegangen.",
            "options": ["seid", "habt", "sind", "haben"],
            "correct_answer": 0,
            "explanation": "Ihr seid gegangen - вы пошли (Perfekt с sein)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich wohne ___ der Stadtmitte.",
            "options": ["in", "an", "auf", "bei"],
            "correct_answer": 0,
            "explanation": "in der Stadtmitte - в центре города"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Das Kind ___ schon gegessen.",
            "options": ["hat", "ist", "habe", "bin"],
            "correct_answer": 0,
            "explanation": "hat gegessen - поел (Perfekt с haben)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Wir treffen uns ___ dem Bahnhof.",
            "options": ["an", "auf", "in", "vor"],
            "correct_answer": 0,
            "explanation": "am Bahnhof - у вокзала"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Sie (она) ___ heute nicht gekommen.",
            "options": ["ist", "hat", "sind", "haben"],
            "correct_answer": 0,
            "explanation": "ist gekommen - пришла (Perfekt с sein)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Das Buch liegt ___ dem Tisch.",
            "options": ["auf", "in", "unter", "neben"],
            "correct_answer": 0,
            "explanation": "auf dem Tisch - на столе"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Er ___ mir nicht geholfen.",
            "options": ["hat", "ist", "habe", "bin"],
            "correct_answer": 0,
            "explanation": "hat nicht geholfen - не помог (Perfekt с haben)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Die Katze schläft ___ dem Sofa.",
            "options": ["auf", "in", "unter", "neben"],
            "correct_answer": 0,
            "explanation": "auf dem Sofa - на диване"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Wir ___ den Film schon gesehen.",
            "options": ["haben", "sind", "seid", "hat"],
            "correct_answer": 0,
            "explanation": "haben gesehen - посмотрели (Perfekt с haben)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich bin ___ 15 Jahren in Berlin.",
            "options": ["seit", "vor", "nach", "für"],
            "correct_answer": 0,
            "explanation": "seit 15 Jahren - уже 15 лет"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Sie (они) ___ uns besucht.",
            "options": ["haben", "sind", "hat", "ist"],
            "correct_answer": 0,
            "explanation": "haben besucht - посетили (Perfekt с haben)"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich fahre ___ drei Tagen nach Hause.",
            "options": ["in", "vor", "nach", "für"],
            "correct_answer": 1,
            "explanation": "vor drei Tagen - три дня назад"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Du ___ mir sehr geholfen.",
            "options": ["hast", "habe", "hat", "haben"],
            "correct_answer": 0,
            "explanation": "Du hast geholfen - ты помог"
        },
        {
            "type": "grammar",
            "question": "Выберите правильный предлог: Ich gehe ___ dem Konzert.",
            "options": ["in", "auf", "zu", "nach"],
            "correct_answer": 2,
            "explanation": "zu dem Konzert - на концерт"
        },
        {
            "type": "grammar",
            "question": "Вставьте правильную форму: Es ___ den ganzen Tag geregnet.",
            "options": ["hat", "ist", "habe", "bin"],
            "correct_answer": 0,
            "explanation": "hat geregnet - шел дождь (Perfekt с haben)"
        }
    ]

    text_input_tasks = [
        {
            "type": "text_input",
            "question": "Как переводится 'arbeiten' на русский?",
            "correct_answer": "работать",
            "explanation": "arbeiten - работать"
        },
        {
            "type": "text_input",
            "question": "Как будет 'Я хочу пить' по-немецки?",
            "correct_answer": "Ich möchte trinken",
            "explanation": "möchten - хотеть (вежливая форма)"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'können'?",
            "correct_answer": "мочь",
            "explanation": "können - мочь, уметь"
        },
        {
            "type": "text_input",
            "question": "Как будет 'вчера' по-немецки?",
            "correct_answer": "gestern",
            "explanation": "gestern - вчера"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'besuchen'?",
            "correct_answer": "посещать",
            "explanation": "besuchen - посещать, навещать"
        },
        {
            "type": "text_input",
            "question": "Как будет 'погода' по-немецки?",
            "correct_answer": "das Wetter",
            "explanation": "das Wetter - погода"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'dürfen'?",
            "correct_answer": "мочь (иметь разрешение)",
            "explanation": "dürfen - иметь разрешение"
        },
        {
            "type": "text_input",
            "question": "Как будет 'отпуск' по-немецки?",
            "correct_answer": "der Urlaub",
            "explanation": "der Urlaub - отпуск"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'wollen'?",
            "correct_answer": "хотеть",
            "explanation": "wollen - хотеть"
        },
        {
            "type": "text_input",
            "question": "Как будет 'вокзал' по-немецки?",
            "correct_answer": "der Bahnhof",
            "explanation": "der Bahnhof - вокзал"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'müssen'?",
            "correct_answer": "должен",
            "explanation": "müssen - должен, вынужден"
        },
        {
            "type": "text_input",
            "question": "Как будет 'квартира' по-немецки?",
            "correct_answer": "die Wohnung",
            "explanation": "die Wohnung - квартира"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'sollen'?",
            "correct_answer": "следует",
            "explanation": "sollen - следует, должен по указанию"
        },
        {
            "type": "text_input",
            "question": "Как будет 'подарок' по-немецки?",
            "correct_answer": "das Geschenk",
            "explanation": "das Geschenk - подарок"
        },
        {
            "type": "text_input",
            "question": "Как будет 'завтрак' по-немецки?",
            "correct_answer": "das Frühstück",
            "explanation": "das Frühstück - завтрак"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'der Flughafen'?",
            "correct_answer": "аэропорт",
            "explanation": "der Flughafen - аэропорт"
        },
        {
            "type": "text_input",
            "question": "Как будет 'футбол' по-немецки?",
            "correct_answer": "der Fußball",
            "explanation": "der Fußball - футбол"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Krankenhaus'?",
            "correct_answer": "больница",
            "explanation": "das Krankenhaus - больница"
        },
        {
            "type": "text_input",
            "question": "Как будет 'рынок' по-немецки?",
            "correct_answer": "der Markt",
            "explanation": "der Markt - рынок"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Zimmer'?",
            "correct_answer": "комната",
            "explanation": "das Zimmer - комната"
        },
        {
            "type": "text_input",
            "question": "Как будет 'фильм' по-немецки?",
            "correct_answer": "der Film",
            "explanation": "der Film - фильм"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Zeitung'?",
            "correct_answer": "газета",
            "explanation": "die Zeitung - газета"
        },
        {
            "type": "text_input",
            "question": "Как будет 'бассейн' по-немецки?",
            "correct_answer": "das Schwimmbad",
            "explanation": "das Schwimmbad - бассейн"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Theater'?",
            "correct_answer": "театр",
            "explanation": "das Theater - театр"
        },
        {
            "type": "text_input",
            "question": "Как будет 'музей' по-немецки?",
            "correct_answer": "das Museum",
            "explanation": "das Museum - музей"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Reise'?",
            "correct_answer": "поездка",
            "explanation": "die Reise - поездка, путешествие"
        },
        {
            "type": "text_input",
            "question": "Как будет 'обед' по-немецки?",
            "correct_answer": "das Mittagessen",
            "explanation": "das Mittagessen - обед"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Problem'?",
            "correct_answer": "проблема",
            "explanation": "das Problem - проблема"
        },
        {
            "type": "text_input",
            "question": "Как будет 'мобильный телефон' по-немецки?",
            "correct_answer": "das Handy",
            "explanation": "das Handy - мобильный телефон"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Hotel'?",
            "correct_answer": "отель",
            "explanation": "das Hotel - отель"
        },
        {
            "type": "text_input",
            "question": "Как будет 'компьютер' по-немецки?",
            "correct_answer": "der Computer",
            "explanation": "der Computer - компьютер"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'das Büro'?",
            "correct_answer": "офис",
            "explanation": "das Büro - офис"
        },
        {
            "type": "text_input",
            "question": "Как будет 'вопрос' по-немецки?",
            "correct_answer": "die Frage",
            "explanation": "die Frage - вопрос"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Gesundheit'?",
            "correct_answer": "здоровье",
            "explanation": "die Gesundheit - здоровье"
        },
        {
            "type": "text_input",
            "question": "Как будет 'спорт' по-немецки?",
            "correct_answer": "der Sport",
            "explanation": "der Sport - спорт"
        }
    ]

    all_tasks = multiple_choice_tasks + grammar_tasks + text_input_tasks

    import random
    selected_tasks = random.sample(all_tasks, min(task_count, len(all_tasks)))

    for i, task in enumerate(selected_tasks):
        task["id"] = i + 1

    return {
        "day": day,
        "level": "A2",
        "title": f"Немецкий язык A2 - День {day}",
        "tasks": selected_tasks
    }
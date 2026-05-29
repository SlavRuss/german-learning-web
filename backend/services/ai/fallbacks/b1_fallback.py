def get_b1_fallback(day: int, task_count: int = 5) -> dict:
    multiple_choice_tasks = [
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Voraussetzung'?",
            "options": ["предпосылка", "возможность", "условие", "требование"],
            "correct_answer": 0,
            "explanation": "Voraussetzung - предпосылка"
        },
        {
            "type": "multiple_choice",
            "question": "Как сказать 'образование' по-немецки?",
            "options": ["die Bildung", "die Schule", "die Universität", "der Beruf"],
            "correct_answer": 0,
            "explanation": "die Bildung - образование"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'obwohl'?",
            "options": ["потому что", "хотя", "если", "когда"],
            "correct_answer": 1,
            "explanation": "obwohl - хотя"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Erfahrung'?",
            "options": ["знание", "опыт", "умение", "навык"],
            "correct_answer": 1,
            "explanation": "die Erfahrung - опыт"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'sich interessieren für'?",
            "options": ["интересоваться", "увлекаться", "заниматься", "любить"],
            "correct_answer": 0,
            "explanation": "sich interessieren für - интересоваться"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Lösung'?",
            "options": ["проблема", "вопрос", "решение", "ответ"],
            "correct_answer": 2,
            "explanation": "die Lösung - решение"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'trotzdem'?",
            "options": ["поэтому", "несмотря на это", "вместо этого", "благодаря"],
            "correct_answer": 1,
            "explanation": "trotzdem - несмотря на это"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Bedeutung'?",
            "options": ["значение", "важность", "смысл", "ценность"],
            "correct_answer": 0,
            "explanation": "die Bedeutung - значение"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'weder...noch'?",
            "options": ["или...или", "ни...ни", "как...так и", "то...то"],
            "correct_answer": 1,
            "explanation": "weder...noch - ни...ни"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Einstellung'?",
            "options": ["установка", "отношение", "настройка", "мнение"],
            "correct_answer": 1,
            "explanation": "die Einstellung - отношение"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'sich bewerben'?",
            "options": ["отдыхать", "подавать заявку", "работать", "учиться"],
            "correct_answer": 1,
            "explanation": "sich bewerben - подавать заявку"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Ausbildung'?",
            "options": ["образование", "обучение", "профессия", "квалификация"],
            "correct_answer": 1,
            "explanation": "die Ausbildung - обучение, профессиональная подготовка"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'um...zu'?",
            "options": ["для того чтобы", "потому что", "хотя", "чтобы не"],
            "correct_answer": 0,
            "explanation": "um...zu - для того чтобы"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Kenntnisse'?",
            "options": ["знания", "навыки", "умения", "способности"],
            "correct_answer": 0,
            "explanation": "die Kenntnisse - знания"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'anstatt'?",
            "options": ["вместо", "кроме", "несмотря на", "благодаря"],
            "correct_answer": 0,
            "explanation": "anstatt - вместо"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Qualität'?",
            "options": ["количество", "качество", "свойство", "характеристика"],
            "correct_answer": 1,
            "explanation": "die Qualität - качество"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'sich kümmern um'?",
            "options": ["заботиться о", "интересоваться", "заниматься", "беспокоиться о"],
            "correct_answer": 0,
            "explanation": "sich kümmern um - заботиться о"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Verbesserung'?",
            "options": ["ухудшение", "улучшение", "изменение", "развитие"],
            "correct_answer": 1,
            "explanation": "die Verbesserung - улучшение"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'zwar...aber'?",
            "options": ["правда...но", "хотя...но", "если...то", "так...как"],
            "correct_answer": 0,
            "explanation": "zwar...aber - правда...но"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Entwicklung'?",
            "options": ["развитие", "изменение", "прогресс", "рост"],
            "correct_answer": 0,
            "explanation": "die Entwicklung - развитие"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'allerdings'?",
            "options": ["однако", "поэтому", "к тому же", "к сожалению"],
            "correct_answer": 0,
            "explanation": "allerdings - однако"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Herausforderung'?",
            "options": ["проблема", "вызов", "препятствие", "трудность"],
            "correct_answer": 1,
            "explanation": "die Herausforderung - вызов"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'je...desto'?",
            "options": ["чем...тем", "если...то", "когда...тогда", "так...как"],
            "correct_answer": 0,
            "explanation": "je...desto - чем...тем"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Nachfrage'?",
            "options": ["предложение", "спрос", "потребность", "запрос"],
            "correct_answer": 1,
            "explanation": "die Nachfrage - спрос"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'sich beschweren'?",
            "options": ["жаловаться", "радоваться", "удивляться", "беспокоиться"],
            "correct_answer": 0,
            "explanation": "sich beschweren - жаловаться"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Ursache'?",
            "options": ["следствие", "причина", "результат", "повод"],
            "correct_answer": 1,
            "explanation": "die Ursache - причина"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'auf jeden Fall'?",
            "options": ["в любом случае", "ни в коем случае", "в основном", "в целом"],
            "correct_answer": 0,
            "explanation": "auf jeden Fall - в любом случае"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Wirkung'?",
            "options": ["действие", "эффект", "результат", "влияние"],
            "correct_answer": 1,
            "explanation": "die Wirkung - эффект"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'sich entscheiden'?",
            "options": ["решать", "выбирать", "принимать решение", "определяться"],
            "correct_answer": 2,
            "explanation": "sich entscheiden - принимать решение"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Verantwortung'?",
            "options": ["обязанность", "ответственность", "долг", "вина"],
            "correct_answer": 1,
            "explanation": "die Verantwortung - ответственность"
        }
    ]

    grammar_tasks = [
        {
            "type": "grammar",
            "question": "Er sagte, dass er morgen ___. (Konjunktiv II)",
            "options": ["kommt", "kommen würde", "gekommen ist", "komme"],
            "correct_answer": 1,
            "explanation": "Konjunktiv II для будущего в прошлом"
        },
        {
            "type": "grammar",
            "question": "___ des Regens blieben wir zu Hause.",
            "options": ["Wegen", "Trotz", "Während", "Durch"],
            "correct_answer": 1,
            "explanation": "Trotz + Genitiv - несмотря на"
        },
        {
            "type": "grammar",
            "question": "Wenn ich Zeit hätte, ___ ich dir helfen.",
            "options": ["würde", "hätte", "wäre", "werde"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II: würde + инфинитив"
        },
        {
            "type": "grammar",
            "question": "Ich weiß nicht, ___ er kommt.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 1,
            "explanation": "ob - ли"
        },
        {
            "type": "grammar",
            "question": "Er arbeitet, ___ er krank ist.",
            "options": ["obwohl", "weil", "dass", "wenn"],
            "correct_answer": 0,
            "explanation": "obwohl - хотя"
        },
        {
            "type": "grammar",
            "question": "Ich freue mich, ___ du gekommen bist.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "dass - что"
        },
        {
            "type": "grammar",
            "question": "___ des schlechten Wetters blieb der Zug stehen.",
            "options": ["Wegen", "Trotz", "Aufgrund", "Dank"],
            "correct_answer": 2,
            "explanation": "Aufgrund + Genitiv - из-за"
        },
        {
            "type": "grammar",
            "question": "Er spricht Deutsch, ___ er erst seit einem Jahr lernt.",
            "options": ["obwohl", "trotzdem", "weil", "dass"],
            "correct_answer": 0,
            "explanation": "obwohl - хотя"
        },
        {
            "type": "grammar",
            "question": "Ich hoffe, ___ du bald kommst.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "dass - что"
        },
        {
            "type": "grammar",
            "question": "___ du früher gekommen wärst, hättest du ihn getroffen.",
            "options": ["Wenn", "Als", "Wann", "Ob"],
            "correct_answer": 0,
            "explanation": "Wenn + Konjunktiv II - если бы"
        },
        {
            "type": "grammar",
            "question": "Er tut so, ___ er alles wüsste.",
            "options": ["als ob", "dass", "weil", "wenn"],
            "correct_answer": 0,
            "explanation": "als ob + Konjunktiv II - как будто"
        },
        {
            "type": "grammar",
            "question": "Ich kann nicht kommen, ___ ich arbeiten muss.",
            "options": ["weil", "obwohl", "dass", "wenn"],
            "correct_answer": 0,
            "explanation": "weil - потому что"
        },
        {
            "type": "grammar",
            "question": "___ er krank war, kam er zur Arbeit.",
            "options": ["Obwohl", "Trotzdem", "Weil", "Dass"],
            "correct_answer": 0,
            "explanation": "Obwohl - хотя"
        },
        {
            "type": "grammar",
            "question": "Ich weiß nicht, ___ er recht hat.",
            "options": ["ob", "dass", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "ob - ли"
        },
        {
            "type": "grammar",
            "question": "Sag mir bitte, ___ du das Buch gelegt hast.",
            "options": ["wohin", "woher", "wann", "warum"],
            "correct_answer": 0,
            "explanation": "wohin - куда"
        },
        {
            "type": "grammar",
            "question": "___ du fleißiger wärst, würdest du bessere Noten bekommen.",
            "options": ["Wenn", "Als", "Wann", "Ob"],
            "correct_answer": 0,
            "explanation": "Wenn + Konjunktiv II - если бы"
        },
        {
            "type": "grammar",
            "question": "Ich kann dir nicht helfen, ___ ich selbst keine Zeit habe.",
            "options": ["denn", "weil", "obwohl", "trotzdem"],
            "correct_answer": 1,
            "explanation": "weil - потому что"
        },
        {
            "type": "grammar",
            "question": "___ der Verspätung kamen wir zu spät.",
            "options": ["Wegen", "Trotz", "Aufgrund", "Dank"],
            "correct_answer": 0,
            "explanation": "Wegen + Genitiv - из-за"
        },
        {
            "type": "grammar",
            "question": "Ich möchte wissen, ___ du das gemacht hast.",
            "options": ["warum", "wann", "wo", "wer"],
            "correct_answer": 0,
            "explanation": "warum - почему"
        },
        {
            "type": "grammar",
            "question": "___ ich jung war, habe ich in Berlin gewohnt.",
            "options": ["Als", "Wenn", "Wann", "Ob"],
            "correct_answer": 0,
            "explanation": "Als - когда (однократное действие в прошлом)"
        },
        {
            "type": "grammar",
            "question": "Ich rufe dich an, ___ ich zu Hause bin.",
            "options": ["sobald", "obwohl", "weil", "dass"],
            "correct_answer": 0,
            "explanation": "sobald - как только"
        },
        {
            "type": "grammar",
            "question": "___ des hohen Preises kaufte er das Auto.",
            "options": ["Trotz", "Wegen", "Aufgrund", "Dank"],
            "correct_answer": 0,
            "explanation": "Trotz + Genitiv - несмотря на"
        },
        {
            "type": "grammar",
            "question": "Kannst du mir sagen, ___ der Bahnhof ist?",
            "options": ["wo", "wohin", "woher", "wann"],
            "correct_answer": 0,
            "explanation": "wo - где"
        },
        {
            "type": "grammar",
            "question": "___ du nicht so laut, könntest du das Geheimnis hören.",
            "options": ["Wärst", "Bist", "Sei", "Wärest"],
            "correct_answer": 0,
            "explanation": "Wärst du nicht so laut - если бы ты не был таким громким"
        },
        {
            "type": "grammar",
            "question": "Ich lerne Deutsch, ___ ich in Deutschland studieren kann.",
            "options": ["damit", "weil", "obwohl", "dass"],
            "correct_answer": 0,
            "explanation": "damit - чтобы"
        }
    ]

    text_input_tasks = [
        {
            "type": "text_input",
            "question": "Как переводится 'die Bedeutung'?",
            "correct_answer": "значение",
            "explanation": "Bedeutung - значение, смысл"
        },
        {
            "type": "text_input",
            "question": "Переведите на немецкий: 'Я интересуюсь музыкой'",
            "correct_answer": "Ich interessiere mich für Musik",
            "explanation": "sich interessieren für - интересоваться чем-то"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Möglichkeit'?",
            "correct_answer": "возможность",
            "explanation": "Möglichkeit - возможность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Несмотря на дождь, мы пошли гулять'",
            "correct_answer": "Trotz des Regens gingen wir spazieren",
            "explanation": "Trotz + Genitiv"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Erfahrung'?",
            "correct_answer": "опыт",
            "explanation": "Erfahrung - опыт"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я хотел бы подать заявку на эту работу'",
            "correct_answer": "Ich möchte mich für diese Stelle bewerben",
            "explanation": "sich bewerben für - подавать заявку на"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Lösung'?",
            "correct_answer": "решение",
            "explanation": "Lösung - решение"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Если бы у меня было время, я бы помог'",
            "correct_answer": "Wenn ich Zeit hätte, würde ich helfen",
            "explanation": "Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Ausbildung'?",
            "correct_answer": "обучение",
            "explanation": "Ausbildung - профессиональное обучение"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Несмотря на усталость, он продолжал работать'",
            "correct_answer": "Trotz der Müdigkeit arbeitete er weiter",
            "explanation": "Trotz + Genitiv"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Verantwortung'?",
            "correct_answer": "ответственность",
            "explanation": "Verantwortung - ответственность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я не знаю, придет ли он'",
            "correct_answer": "Ich weiß nicht, ob er kommt",
            "explanation": "ob - ли"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Herausforderung'?",
            "correct_answer": "вызов",
            "explanation": "Herausforderung - вызов"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Чем больше я учу, тем больше знаю'",
            "correct_answer": "Je mehr ich lerne, desto mehr weiß ich",
            "explanation": "je...desto - чем...тем"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Qualität'?",
            "correct_answer": "качество",
            "explanation": "Qualität - качество"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он ведет себя так, как будто ничего не знает'",
            "correct_answer": "Er tut so, als ob er nichts wüsste",
            "explanation": "als ob + Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Entwicklung'?",
            "correct_answer": "развитие",
            "explanation": "Entwicklung - развитие"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я звоню тебе, как только приду домой'",
            "correct_answer": "Ich rufe dich an, sobald ich nach Hause komme",
            "explanation": "sobald - как только"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Nachfrage'?",
            "correct_answer": "спрос",
            "explanation": "Nachfrage - спрос"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он работает, хотя болен'",
            "correct_answer": "Er arbeitet, obwohl er krank ist",
            "explanation": "obwohl - хотя"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Ursache'?",
            "correct_answer": "причина",
            "explanation": "Ursache - причина"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Правда, он молод, но очень талантлив'",
            "correct_answer": "Er ist zwar jung, aber sehr talentiert",
            "explanation": "zwar...aber - правда...но"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Wirkung'?",
            "correct_answer": "эффект",
            "explanation": "Wirkung - эффект"
        }
    ]

    all_tasks = multiple_choice_tasks + grammar_tasks + text_input_tasks

    import random
    selected_tasks = random.sample(all_tasks, min(task_count, len(all_tasks)))

    for i, task in enumerate(selected_tasks):
        task["id"] = i + 1

    return {
        "day": day,
        "level": "B1",
        "title": f"Немецкий язык B1 - День {day}",
        "tasks": selected_tasks
    }
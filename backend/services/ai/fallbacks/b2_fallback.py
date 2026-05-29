def get_b2_fallback(day: int, task_count: int = 5) -> dict:
    multiple_choice_tasks = [
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Nachhaltigkeit'?",
            "options": ["устойчивость", "скорость", "безопасность", "качество"],
            "correct_answer": 0,
            "explanation": "Nachhaltigkeit - устойчивое развитие"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Aufsatz'?",
            "options": ["сочинение", "статья", "книга", "журнал"],
            "correct_answer": 0,
            "explanation": "Aufsatz - сочинение, эссе"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Wirtschaft'?",
            "options": ["экономика", "политика", "культура", "наука"],
            "correct_answer": 0,
            "explanation": "die Wirtschaft - экономика"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Forschung'?",
            "options": ["исследование", "разработка", "наука", "технология"],
            "correct_answer": 0,
            "explanation": "die Forschung - исследование"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'allerdings'?",
            "options": ["однако", "поэтому", "несмотря", "впрочем"],
            "correct_answer": 0,
            "explanation": "allerdings - однако"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Globalisierung'?",
            "options": ["глобализация", "интеграция", "унификация", "стандартизация"],
            "correct_answer": 0,
            "explanation": "die Globalisierung - глобализация"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'trotz'?",
            "options": ["благодаря", "несмотря на", "вместо", "из-за"],
            "correct_answer": 1,
            "explanation": "trotz - несмотря на"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Demokratie'?",
            "options": ["монархия", "диктатура", "демократия", "республика"],
            "correct_answer": 2,
            "explanation": "die Demokratie - демократия"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'sich auseinandersetzen mit'?",
            "options": ["заниматься", "анализировать", "изучать", "разбираться с"],
            "correct_answer": 3,
            "explanation": "sich auseinandersetzen mit - разбираться с, заниматься"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Umweltschutz'?",
            "options": ["защита природы", "защита окружающей среды", "экология", "природа"],
            "correct_answer": 1,
            "explanation": "der Umweltschutz - защита окружающей среды"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'demnach'?",
            "options": ["следовательно", "однако", "несмотря", "вероятно"],
            "correct_answer": 0,
            "explanation": "demnach - следовательно"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Konsequenz'?",
            "options": ["последствие", "причина", "решение", "результат"],
            "correct_answer": 0,
            "explanation": "die Konsequenz - последствие"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'in Bezug auf'?",
            "options": ["по поводу", "в отношении", "относительно", "касательно"],
            "correct_answer": 1,
            "explanation": "in Bezug auf - в отношении"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Wissenschaft'?",
            "options": ["наука", "знание", "исследование", "образование"],
            "correct_answer": 0,
            "explanation": "die Wissenschaft - наука"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'angesichts'?",
            "options": ["ввиду", "несмотря на", "благодаря", "вопреки"],
            "correct_answer": 0,
            "explanation": "angesichts - ввиду"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Technologie'?",
            "options": ["техника", "технология", "изобретение", "инновация"],
            "correct_answer": 1,
            "explanation": "die Technologie - технология"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'grundsätzlich'?",
            "options": ["в принципе", "в основном", "в целом", "существенно"],
            "correct_answer": 0,
            "explanation": "grundsätzlich - в принципе"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Kommunikation'?",
            "options": ["общение", "коммуникация", "связь", "информация"],
            "correct_answer": 1,
            "explanation": "die Kommunikation - коммуникация"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'folglich'?",
            "options": ["следовательно", "однако", "потому что", "если"],
            "correct_answer": 0,
            "explanation": "folglich - следовательно"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Infrastruktur'?",
            "options": ["инфраструктура", "архитектура", "строительство", "транспорт"],
            "correct_answer": 0,
            "explanation": "die Infrastruktur - инфраструктура"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'hingegen'?",
            "options": ["напротив", "однако", "тем не менее", "с другой стороны"],
            "correct_answer": 3,
            "explanation": "hingegen - с другой стороны"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Strategie'?",
            "options": ["стратегия", "тактика", "план", "метод"],
            "correct_answer": 0,
            "explanation": "die Strategie - стратегия"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'inzwischen'?",
            "options": ["тем временем", "между тем", "теперь", "сейчас"],
            "correct_answer": 0,
            "explanation": "inzwischen - тем временем"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Analyse'?",
            "options": ["анализ", "синтез", "исследование", "оценка"],
            "correct_answer": 0,
            "explanation": "die Analyse - анализ"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'vor allem'?",
            "options": ["прежде всего", "особенно", "главным образом", "в основном"],
            "correct_answer": 0,
            "explanation": "vor allem - прежде всего"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Migration'?",
            "options": ["миграция", "иммиграция", "эмиграция", "переселение"],
            "correct_answer": 0,
            "explanation": "die Migration - миграция"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'bezüglich'?",
            "options": ["относительно", "касательно", "по поводу", "в отношении"],
            "correct_answer": 0,
            "explanation": "bezüglich - относительно"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Integration'?",
            "options": ["интеграция", "адаптация", "включение", "объединение"],
            "correct_answer": 0,
            "explanation": "die Integration - интеграция"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'unter anderem'?",
            "options": ["в том числе", "между прочим", "в частности", "например"],
            "correct_answer": 0,
            "explanation": "unter anderem - в том числе"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Konkurrenz'?",
            "options": ["конкуренция", "соперничество", "борьба", "противостояние"],
            "correct_answer": 0,
            "explanation": "die Konkurrenz - конкуренция"
        }
    ]

    grammar_tasks = [
        {
            "type": "grammar",
            "question": "Das Haus ___ gebaut. (Passiv Präsens)",
            "options": ["wird", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv: wird gebaut"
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
            "question": "Je mehr er arbeitet, ___ müde er wird.",
            "options": ["desto", "als", "so", "wie"],
            "correct_answer": 0,
            "explanation": "je...desto - чем...тем"
        },
        {
            "type": "grammar",
            "question": "Er tut so, ___ er nichts wüsste.",
            "options": ["als ob", "dass", "weil", "wenn"],
            "correct_answer": 0,
            "explanation": "als ob + Konjunktiv II - как будто"
        },
        {
            "type": "grammar",
            "question": "Das Buch ___ von vielen gelesen.",
            "options": ["wird", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv Präsens: wird gelesen"
        },
        {
            "type": "grammar",
            "question": "Hätte ich das gewusst, ___ ich anders gehandelt.",
            "options": ["hätte", "würde", "wäre", "habe"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II: hätte gehandelt"
        },
        {
            "type": "grammar",
            "question": "Die Prüfung ___ von allen Schülern bestanden.",
            "options": ["wurde", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv Präteritum: wurde bestanden"
        },
        {
            "type": "grammar",
            "question": "___ du mir geholfen, wäre ich pünktlich gewesen.",
            "options": ["Hättest", "Würdest", "Wärest", "Könntest"],
            "correct_answer": 0,
            "explanation": "Hättest + Partizip - если бы ты помог"
        },
        {
            "type": "grammar",
            "question": "Je mehr du übst, ___ besser wirst du.",
            "options": ["desto", "als", "so", "wie"],
            "correct_answer": 0,
            "explanation": "je...desto - чем...тем"
        },
        {
            "type": "grammar",
            "question": "Der Brief ___ bereits geschrieben.",
            "options": ["ist", "wird", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Zustandspassiv: ist geschrieben"
        },
        {
            "type": "grammar",
            "question": "___ ich mehr Zeit, würde ich reisen.",
            "options": ["Hätte", "Würde", "Wäre", "Könnte"],
            "correct_answer": 0,
            "explanation": "Hätte ich Zeit - если бы у меня было время"
        },
        {
            "type": "grammar",
            "question": "Das Essen ___ schon zubereitet.",
            "options": ["ist", "wird", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Zustandspassiv: ist zubereitet"
        },
        {
            "type": "grammar",
            "question": "Es wird erwartet, ___ er kommt.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "dass - что"
        },
        {
            "type": "grammar",
            "question": "Die Aufgabe ___ von mir gelöst werden.",
            "options": ["muss", "soll", "kann", "will"],
            "correct_answer": 0,
            "explanation": "Passiv mit Modalverb: muss gelöst werden"
        },
        {
            "type": "grammar",
            "question": "___ es nicht so teuer, würde ich es kaufen.",
            "options": ["Wäre", "Hätte", "Würde", "Könnte"],
            "correct_answer": 0,
            "explanation": "Wäre es nicht so teuer - если бы оно не было таким дорогим"
        },
        {
            "type": "grammar",
            "question": "Das Projekt ___ von einer Firma durchgeführt.",
            "options": ["wurde", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv Präteritum: wurde durchgeführt"
        },
        {
            "type": "grammar",
            "question": "Ich wünschte, ich ___ mehr Zeit.",
            "options": ["hätte", "würde", "wäre", "könnte"],
            "correct_answer": 0,
            "explanation": "Ich wünschte, ich hätte - я бы хотел, чтобы у меня было"
        },
        {
            "type": "grammar",
            "question": "Die Ware ___ erst morgen geliefert.",
            "options": ["wird", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv: wird geliefert"
        },
        {
            "type": "grammar",
            "question": "___ du früher gekommen, hättest du ihn gesehen.",
            "options": ["Wärst", "Hättest", "Würdest", "Könntest"],
            "correct_answer": 0,
            "explanation": "Wärst du früher gekommen - если бы ты пришел раньше"
        },
        {
            "type": "grammar",
            "question": "Das Haus ___ renoviert werden.",
            "options": ["muss", "soll", "kann", "will"],
            "correct_answer": 0,
            "explanation": "muss renoviert werden - должно быть отремонтировано"
        },
        {
            "type": "grammar",
            "question": "Es freut mich, ___ du gekommen bist.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "dass - что"
        },
        {
            "type": "grammar",
            "question": "Die Straße ___ repariert.",
            "options": ["wird", "ist", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Passiv: wird repariert"
        },
        {
            "type": "grammar",
            "question": "Ich hätte nie gedacht, ___ es so einfach wäre.",
            "options": ["dass", "ob", "wenn", "als"],
            "correct_answer": 0,
            "explanation": "dass - что"
        },
        {
            "type": "grammar",
            "question": "___ er krank, wäre er gekommen.",
            "options": ["Wäre", "Hätte", "Würde", "Könnte"],
            "correct_answer": 0,
            "explanation": "Wäre er krank - если бы он был болен"
        },
        {
            "type": "grammar",
            "question": "Der Antrag ___ noch nicht genehmigt.",
            "options": ["ist", "wird", "hat", "war"],
            "correct_answer": 0,
            "explanation": "Zustandspassiv: ist noch nicht genehmigt"
        }
    ]

    text_input_tasks = [
        {
            "type": "text_input",
            "question": "Как переводится 'die Forschung'?",
            "correct_answer": "исследование",
            "explanation": "Forschung - исследование, наука"
        },
        {
            "type": "text_input",
            "question": "Выразите мнение: 'Я считаю, что это важно'",
            "correct_answer": "Ich finde, dass das wichtig ist",
            "explanation": "Выражение мнения с dass"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Entwicklung'?",
            "correct_answer": "развитие",
            "explanation": "Entwicklung - развитие"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Дом будет построен в следующем году'",
            "correct_answer": "Das Haus wird nächstes Jahr gebaut",
            "explanation": "Passiv: wird gebaut"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Globalisierung'?",
            "correct_answer": "глобализация",
            "explanation": "Globalisierung - глобализация"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Если бы у меня было больше времени, я бы выучил немецкий'",
            "correct_answer": "Wenn ich mehr Zeit hätte, würde ich Deutsch lernen",
            "explanation": "Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Demokratie'?",
            "correct_answer": "демократия",
            "explanation": "Demokratie - демократия"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Чем больше вы практикуетесь, тем лучше говорите'",
            "correct_answer": "Je mehr du übst, desto besser sprichst du",
            "explanation": "je...desto - чем...тем"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Strategie'?",
            "correct_answer": "стратегия",
            "explanation": "Strategie - стратегия"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Документ должен быть подписан завтра'",
            "correct_answer": "Das Dokument muss morgen unterschrieben werden",
            "explanation": "Passiv с Modalverb"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Kommunikation'?",
            "correct_answer": "коммуникация",
            "explanation": "Kommunikation - коммуникация"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он ведет себя так, как будто он босс'",
            "correct_answer": "Er tut so, als ob er der Chef wäre",
            "explanation": "als ob + Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Infrastruktur'?",
            "correct_answer": "инфраструктура",
            "explanation": "Infrastruktur - инфраструктура"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Книга читается многими'",
            "correct_answer": "Das Buch wird von vielen gelesen",
            "explanation": "Passiv"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Analyse'?",
            "correct_answer": "анализ",
            "explanation": "Analyse - анализ"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Работа была выполнена в срок'",
            "correct_answer": "Die Arbeit wurde rechtzeitig erledigt",
            "explanation": "Passiv Präteritum"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Migration'?",
            "correct_answer": "миграция",
            "explanation": "Migration - миграция"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Письмо уже написано'",
            "correct_answer": "Der Brief ist bereits geschrieben",
            "explanation": "Zustandspassiv"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Integration'?",
            "correct_answer": "интеграция",
            "explanation": "Integration - интеграция"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Если бы я знал ответ, я бы сказал'",
            "correct_answer": "Wenn ich die Antwort wüsste, würde ich sie sagen",
            "explanation": "Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Konkurrenz'?",
            "correct_answer": "конкуренция",
            "explanation": "Konkurrenz - конкуренция"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Проект был успешно завершен'",
            "correct_answer": "Das Projekt wurde erfolgreich abgeschlossen",
            "explanation": "Passiv Präteritum"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Wissenschaft'?",
            "correct_answer": "наука",
            "explanation": "Wissenschaft - наука"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я хочу, чтобы ты пришел'",
            "correct_answer": "Ich möchte, dass du kommst",
            "explanation": "dass - что"
        }
    ]

    all_tasks = multiple_choice_tasks + grammar_tasks + text_input_tasks

    import random
    selected_tasks = random.sample(all_tasks, min(task_count, len(all_tasks)))

    for i, task in enumerate(selected_tasks):
        task["id"] = i + 1

    return {
        "day": day,
        "level": "B2",
        "title": f"Немецкий язык B2 - День {day}",
        "tasks": selected_tasks
    }
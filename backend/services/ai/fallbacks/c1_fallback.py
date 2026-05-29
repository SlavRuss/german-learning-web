def get_c1_fallback(day: int, task_count: int = 5) -> dict:
    multiple_choice_tasks = [
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Das ist nicht mein Bier'?",
            "options": ["это не моё пиво", "это не моё дело", "это не вкусно", "это не моя проблема"],
            "correct_answer": 1,
            "explanation": "идиома означает 'это не моё дело'"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Rechtslage'?",
            "options": ["правовая ситуация", "правовая норма", "судебный процесс", "закон"],
            "correct_answer": 0,
            "explanation": "Rechtslage - правовая ситуация"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'die Konsequenz'?",
            "options": ["последствие", "причина", "решение", "результат"],
            "correct_answer": 0,
            "explanation": "Konsequenz - последствие"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'das Phänomen'?",
            "options": ["феномен", "явление", "событие", "факт"],
            "correct_answer": 0,
            "explanation": "das Phänomen - феномен"
        },
        {
            "type": "multiple_choice",
            "question": "Что значит 'die Priorität'?",
            "options": ["приоритет", "возможность", "необходимость", "важность"],
            "correct_answer": 0,
            "explanation": "Priorität - приоритет"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Die Katze im Sack kaufen'?",
            "options": ["купить кота в мешке", "обмануться", "совершить ошибку", "потратить деньги зря"],
            "correct_answer": 0,
            "explanation": "идиома означает 'купить кота в мешке'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'der Sachverhalt'?",
            "options": ["обстоятельство", "факт", "ситуация", "положение дел"],
            "correct_answer": 3,
            "explanation": "der Sachverhalt - положение дел"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'in Anbetracht'?",
            "options": ["ввиду", "несмотря на", "благодаря", "вопреки"],
            "correct_answer": 0,
            "explanation": "in Anbetracht - ввиду, учитывая"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Diskrepanz'?",
            "options": ["различие", "расхождение", "противоречие", "несоответствие"],
            "correct_answer": 3,
            "explanation": "die Diskrepanz - несоответствие"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Tomaten auf den Augen haben'?",
            "options": ["иметь помидоры на глазах", "не замечать очевидного", "быть слепым", "ошибаться"],
            "correct_answer": 1,
            "explanation": "идиома означает 'не замечать очевидного'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Ambivalenz'?",
            "options": ["двойственность", "неопределенность", "противоречивость", "амбивалентность"],
            "correct_answer": 3,
            "explanation": "die Ambivalenz - амбивалентность"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'respektive'?",
            "options": ["соответственно", "уважительно", "относительно", "касательно"],
            "correct_answer": 0,
            "explanation": "respektive - соответственно"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Implementierung'?",
            "options": ["внедрение", "реализация", "выполнение", "осуществление"],
            "correct_answer": 0,
            "explanation": "die Implementierung - внедрение"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Schwein haben'?",
            "options": ["иметь свинью", "повезти", "быть грязным", "быть счастливым"],
            "correct_answer": 1,
            "explanation": "идиома означает 'повезти'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Relevanz'?",
            "options": ["релевантность", "актуальность", "важность", "значимость"],
            "correct_answer": 0,
            "explanation": "die Relevanz - релевантность"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'insofern'?",
            "options": ["поскольку", "в этом смысле", "настолько", "в той степени"],
            "correct_answer": 1,
            "explanation": "insofern - в этом смысле"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Authentizität'?",
            "options": ["аутентичность", "подлинность", "достоверность", "оригинальность"],
            "correct_answer": 0,
            "explanation": "die Authentizität - аутентичность"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Die Fliege machen'?",
            "options": ["сделать муху", "уйти, сбежать", "отвлечься", "ошибиться"],
            "correct_answer": 1,
            "explanation": "идиома означает 'уйти, сбежать'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Divergenz'?",
            "options": ["расхождение", "различие", "расхождение во мнениях", "дивергенция"],
            "correct_answer": 3,
            "explanation": "die Divergenz - дивергенция"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'nichtsdestotrotz'?",
            "options": ["тем не менее", "несмотря ни на что", "однако", "все равно"],
            "correct_answer": 0,
            "explanation": "nichtsdestotrotz - тем не менее"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Partizipation'?",
            "options": ["участие", "партиципация", "вовлеченность", "соучастие"],
            "correct_answer": 0,
            "explanation": "die Partizipation - участие"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Den Nagel auf den Kopf treffen'?",
            "options": ["попасть гвоздём в голову", "попасть в точку", "сказать правду", "ошибиться"],
            "correct_answer": 1,
            "explanation": "идиома означает 'попасть в точку'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Restriktion'?",
            "options": ["ограничение", "рестрикция", "запрет", "сдерживание"],
            "correct_answer": 0,
            "explanation": "die Restriktion - ограничение"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'ungeachtet'?",
            "options": ["несмотря на", "независимо от", "вопреки", "не обращая внимания на"],
            "correct_answer": 0,
            "explanation": "ungeachtet - несмотря на"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Kohärenz'?",
            "options": ["когерентность", "связность", "последовательность", "единство"],
            "correct_answer": 0,
            "explanation": "die Kohärenz - когерентность"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает идиома 'Die Kirche im Dorf lassen'?",
            "options": ["оставить церковь в деревне", "не преувеличивать", "успокоиться", "вернуться к реальности"],
            "correct_answer": 1,
            "explanation": "идиома означает 'не преувеличивать'"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Prävention'?",
            "options": ["профилактика", "предотвращение", "превенция", "предупреждение"],
            "correct_answer": 0,
            "explanation": "die Prävention - профилактика"
        },
        {
            "type": "multiple_choice",
            "question": "Что означает 'indes'?",
            "options": ["между тем", "однако", "тем временем", "в то время как"],
            "correct_answer": 1,
            "explanation": "indes - однако"
        },
        {
            "type": "multiple_choice",
            "question": "Как переводится 'die Subvention'?",
            "options": ["субсидия", "дотация", "помощь", "поддержка"],
            "correct_answer": 0,
            "explanation": "die Subvention - субсидия"
        }
    ]

    grammar_tasks = [
        {
            "type": "grammar",
            "question": "Hättest du mich gefragt, ___ ich dir geholfen.",
            "options": ["hätte", "würde", "habe", "werde"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II в главном предложении"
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
            "question": "Es ist wichtig, dass er ___. (Konjunktiv I)",
            "options": ["kommt", "komme", "käme", "gekommen"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I для косвенной речи"
        },
        {
            "type": "grammar",
            "question": "Man sagt, dass er reich ___. (Konjunktiv I)",
            "options": ["ist", "sei", "wäre", "gewesen"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I для передачи чужих слов"
        },
        {
            "type": "grammar",
            "question": "Ich wünschte, ich ___ mehr Zeit.",
            "options": ["hätte", "habe", "würde haben", "hatte"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II для нереального желания"
        },
        {
            "type": "grammar",
            "question": "Er behauptet, dass er die Wahrheit ___. (Konjunktiv I)",
            "options": ["sagt", "sage", "sagte", "gesagt hat"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I в косвенной речи"
        },
        {
            "type": "grammar",
            "question": "___ ich doch mehr Geld!",
            "options": ["Hätte", "Würde", "Wäre", "Könnte"],
            "correct_answer": 0,
            "explanation": "Hätte ich doch - если бы у меня было (эмоциональное желание)"
        },
        {
            "type": "grammar",
            "question": "Sie fragte, wo er ___. (Konjunktiv I)",
            "options": ["ist", "sei", "wäre", "gewesen"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I в косвенном вопросе"
        },
        {
            "type": "grammar",
            "question": "Er gab vor, krank ___.",
            "options": ["zu sein", "sei", "wäre", "ist"],
            "correct_answer": 0,
            "explanation": "Infinitiv mit zu"
        },
        {
            "type": "grammar",
            "question": "Ich bin sicher, dass er es ___. (Indikativ)",
            "options": ["tut", "tue", "täte", "getan hat"],
            "correct_answer": 0,
            "explanation": "Indikativ в уверенных утверждениях"
        },
        {
            "type": "grammar",
            "question": "Es scheint, als ___ es regnen.",
            "options": ["würde", "hat", "wird", "ist"],
            "correct_answer": 0,
            "explanation": "als würde - как будто"
        },
        {
            "type": "grammar",
            "question": "Der Professor meint, dass die These richtig ___. (Konjunktiv I)",
            "options": ["ist", "sei", "wäre", "gewesen"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I для мнений"
        },
        {
            "type": "grammar",
            "question": "Wenn ich du ___ , würde ich es nicht tun.",
            "options": ["wäre", "hätte", "würde", "bin"],
            "correct_answer": 0,
            "explanation": "Wenn ich du wäre - на твоем месте"
        },
        {
            "type": "grammar",
            "question": "Er sagte, er ___ später kommen.",
            "options": ["würde", "wird", "ist", "war"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II для будущего в прошлом"
        },
        {
            "type": "grammar",
            "question": "Man munkelt, dass er gestorben ___. (Konjunktiv I)",
            "options": ["ist", "sei", "wäre", "gewesen"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I для слухов"
        },
        {
            "type": "grammar",
            "question": "Ich wäre froh gewesen, wenn ich es ___.",
            "options": ["gewusst hätte", "wusste", "weiß", "wissen würde"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II Plusquamperfekt"
        },
        {
            "type": "grammar",
            "question": "Es ist möglich, dass er schon ___. (Konjunktiv I)",
            "options": ["angekommen ist", "angekommen sei", "ankäme", "ankommen würde"],
            "correct_answer": 1,
            "explanation": "Konjunktiv I для возможности"
        },
        {
            "type": "grammar",
            "question": "Er tat so, als ___ er nichts gehört.",
            "options": ["hätte", "hatte", "würde", "ist"],
            "correct_answer": 0,
            "explanation": "als hätte - как будто"
        },
        {
            "type": "grammar",
            "question": "Sie behauptete, dass sie den Schlüssel ___. (Konjunktiv I Perfekt)",
            "options": ["verloren habe", "verloren hat", "verliert", "verlieren würde"],
            "correct_answer": 0,
            "explanation": "Konjunktiv I Perfekt"
        },
        {
            "type": "grammar",
            "question": "Ich wünschte, du ___ morgen kommen könntest.",
            "options": ["könntest", "kannst", "konntest", "können würdest"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II для невыполнимых желаний"
        },
        {
            "type": "grammar",
            "question": "Der Zeuge gab an, dass er nichts ___. (Konjunktiv I Perfekt)",
            "options": ["gesehen habe", "sah", "sieht", "sehen würde"],
            "correct_answer": 0,
            "explanation": "Konjunktiv I Perfekt"
        },
        {
            "type": "grammar",
            "question": "Es wäre schön, wenn du ___.",
            "options": ["kämest", "kommst", "gekommen bist", "kommen wirst"],
            "correct_answer": 0,
            "explanation": "Konjunktiv II"
        },
        {
            "type": "grammar",
            "question": "Er erzählte, dass er in Berlin ___. (Konjunktiv I)",
            "options": ["wohne", "wohnt", "wohnen würde", "gewohnt hat"],
            "correct_answer": 0,
            "explanation": "Konjunktiv I для косвенной речи"
        },
        {
            "type": "grammar",
            "question": "An deiner Stelle ___ ich vorsichtiger sein.",
            "options": ["würde", "hätte", "wäre", "könnte"],
            "correct_answer": 0,
            "explanation": "An deiner Stelle würde - на твоем месте я бы"
        },
        {
            "type": "grammar",
            "question": "Er spricht Deutsch, als ___ er Deutscher.",
            "options": ["wäre", "ist", "würde", "hätte"],
            "correct_answer": 0,
            "explanation": "als wäre - как будто он"
        }
    ]

    text_input_tasks = [
        {
            "type": "text_input",
            "question": "Как переводится 'die Konsequenz'?",
            "correct_answer": "последствие",
            "explanation": "Konsequenz - последствие, вывод"
        },
        {
            "type": "text_input",
            "question": "Переведите сложное предложение: 'Если бы я знал, я бы пришел'",
            "correct_answer": "Wenn ich gewusst hätte, wäre ich gekommen",
            "explanation": "Konjunktiv II Perfekt - нереальное условие в прошлом"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Voraussetzung'?",
            "correct_answer": "предпосылка",
            "explanation": "Voraussetzung - предпосылка"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Говорят, что он очень богат'",
            "correct_answer": "Man sagt, dass er sehr reich sei",
            "explanation": "Konjunktiv I для передачи слухов"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Relevanz'?",
            "correct_answer": "релевантность",
            "explanation": "Relevanz - релевантность, актуальность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'На твоем месте я бы не пошел туда'",
            "correct_answer": "An deiner Stelle würde ich nicht dorthin gehen",
            "explanation": "Konjunktiv II для совета"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Authentizität'?",
            "correct_answer": "аутентичность",
            "explanation": "Authentizität - аутентичность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он ведет себя так, как будто он владелец'",
            "correct_answer": "Er tut so, als ob er der Besitzer wäre",
            "explanation": "als ob + Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Ambivalenz'?",
            "correct_answer": "амбивалентность",
            "explanation": "Ambivalenz - амбивалентность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я хотел бы, чтобы ты был здесь'",
            "correct_answer": "Ich wünschte, du wärst hier",
            "explanation": "Konjunktiv II для желания"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Implementierung'?",
            "correct_answer": "внедрение",
            "explanation": "Implementierung - внедрение"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он утверждает, что ничего не видел'",
            "correct_answer": "Er behauptet, dass er nichts gesehen habe",
            "explanation": "Konjunktiv I Perfekt"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Diskrepanz'?",
            "correct_answer": "несоответствие",
            "explanation": "Diskrepanz - несоответствие"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Было бы хорошо, если бы ты пришел'",
            "correct_answer": "Es wäre schön, wenn du kämest",
            "explanation": "Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Partizipation'?",
            "correct_answer": "участие",
            "explanation": "Partizipation - участие"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он спросил, где я живу'",
            "correct_answer": "Er fragte, wo ich wohne",
            "explanation": "Konjunktiv I для косвенного вопроса"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Restriktion'?",
            "correct_answer": "ограничение",
            "explanation": "Restriktion - ограничение"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Она сказала, что завтра придет'",
            "correct_answer": "Sie sagte, dass sie morgen komme",
            "explanation": "Konjunktiv I для косвенной речи"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Kohärenz'?",
            "correct_answer": "когерентность",
            "explanation": "Kohärenz - когерентность, связность"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Если бы не дождь, мы бы пошли гулять'",
            "correct_answer": "Wenn es nicht regnen würde, gingen wir spazieren",
            "explanation": "Konjunktiv II"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Prävention'?",
            "correct_answer": "профилактика",
            "explanation": "Prävention - профилактика"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Он утверждает, что прав'",
            "correct_answer": "Er behauptet, dass er recht habe",
            "explanation": "Konjunktiv I"
        },
        {
            "type": "text_input",
            "question": "Как переводится 'die Subvention'?",
            "correct_answer": "субсидия",
            "explanation": "Subvention - субсидия"
        },
        {
            "type": "text_input",
            "question": "Переведите: 'Я бы на твоем месте согласился'",
            "correct_answer": "Ich würde an deiner Stelle zustimmen",
            "explanation": "Konjunktiv II для совета"
        }
    ]

    all_tasks = multiple_choice_tasks + grammar_tasks + text_input_tasks

    import random
    selected_tasks = random.sample(all_tasks, min(task_count, len(all_tasks)))

    for i, task in enumerate(selected_tasks):
        task["id"] = i + 1

    return {
        "day": day,
        "level": "C1",
        "title": f"Немецкий язык C1 - День {day}",
        "tasks": selected_tasks
    }
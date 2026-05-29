const alphabet = [
    { letter: "A", transcription: "[а]", russian: "А", example: "Apfel (яблоко)" },
    { letter: "B", transcription: "[бэ]", russian: "Б", example: "Buch (книга)" },
    { letter: "C", transcription: "[цэ]", russian: "Ц/К", example: "Computer (компьютер)" },
    { letter: "D", transcription: "[дэ]", russian: "Д", example: "Dach (крыша)" },
    { letter: "E", transcription: "[э]", russian: "Э", example: "Esel (осёл)" },
    { letter: "F", transcription: "[эф]", russian: "Ф", example: "Fisch (рыба)" },
    { letter: "G", transcription: "[гэ]", russian: "Г", example: "Garten (сад)" },
    { letter: "H", transcription: "[ха]", russian: "Х", example: "Haus (дом)" },
    { letter: "I", transcription: "[и]", russian: "И", example: "Igel (ёж)" },
    { letter: "J", transcription: "[йот]", russian: "Й", example: "Jahr (год)" },
    { letter: "K", transcription: "[ка]", russian: "К", example: "Kaffee (кофе)" },
    { letter: "L", transcription: "[эль]", russian: "Л", example: "Lampe (лампа)" },
    { letter: "M", transcription: "[эм]", russian: "М", example: "Mutter (мать)" },
    { letter: "N", transcription: "[эн]", russian: "Н", example: "Nacht (ночь)" },
    { letter: "O", transcription: "[о]", russian: "О", example: "Ohr (ухо)" },
    { letter: "P", transcription: "[пэ]", russian: "П", example: "Papier (бумага)" },
    { letter: "Q", transcription: "[ку]", russian: "Кв", example: "Quelle (источник)" },
    { letter: "R", transcription: "[эр]", russian: "Р", example: "Regen (дождь)" },
    { letter: "S", transcription: "[эс]", russian: "С/З", example: "Sonne (солнце)" },
    { letter: "T", transcription: "[тэ]", russian: "Т", example: "Tisch (стол)" },
    { letter: "U", transcription: "[у]", russian: "У", example: "Uhr (часы)" },
    { letter: "V", transcription: "[фау]", russian: "Ф", example: "Vater (отец)" },
    { letter: "W", transcription: "[вэ]", russian: "В", example: "Wasser (вода)" },
    { letter: "X", transcription: "[икс]", russian: "Кс", example: "Xylophon (ксилофон)" },
    { letter: "Y", transcription: "[ипсилон]", russian: "Ю/И", example: "Yacht (яхта)" },
    { letter: "Z", transcription: "[цэт]", russian: "Ц", example: "Zoo (зоопарк)" },
    { letter: "Ä", transcription: "[э]", russian: "Э", example: "Äpfel (яблоки)" },
    { letter: "Ö", transcription: "[ё]", russian: "Ё", example: "Öl (масло)" },
    { letter: "Ü", transcription: "[ю]", russian: "Ю", example: "Übung (упражнение)" },
    { letter: "ß", transcription: "[эсцет]", russian: "Сс", example: "Straße (улица)" }
];

function renderAlphabet() {
    const grid = document.getElementById('alphabetGrid');
    grid.innerHTML = alphabet.map(item => `
        <div class="letter-card">
            <div class="letter-german">${item.letter}</div>
            <div class="letter-transcription">${item.transcription}</div>
            <div class="letter-russian">🔊 Похоже на: ${item.russian}</div>
            <div class="example-word">📝 ${item.example}</div>
        </div>
    `).join('');
}

renderAlphabet();
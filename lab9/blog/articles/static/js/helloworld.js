var groupmates = [
    {
        name: "Маргарита",
        group: "БСТ52256",
        age: 25,
        marks: [4, 5, 5, 5, 4]
    },
    {
        name: "Дмитрий",
        group: "БСТ52256",
        age: 25,
        marks: [5, 5, 5, 5, 5]
    },
    {
        name: "Оксана",
        group: "БСТ52257",
        age: 19,
        marks: [3, 5, 4, 3, 5]
    },
    {
        name: "Андрей",
        group: "БСТ52258",
        age: 18,
        marks: [5, 5, 5, 4, 5]
    },
    {
        name: "Алина",
        group: "БСТ52257",
        age: 19,
        marks: [4, 4, 5, 5, 5]
    }
];

var rpad = function(str, length) {
    // js не поддерживает добавление нужного количества символов справа от строки
    // то есть аналога ljust из Python здесь нет

    str = str.toString(); // преобразование в строку

    while (str.length < length) {
        str = str + ' '; // добавление пробела в конец строки
    }

    return str; // когда все пробелы добавлены, вернуть строку
};


var printStudents = function(students) {
    // вывод заголовка таблицы
    console.log(
        rpad("Имя студента", 15),
        rpad("Группа", 8),
        rpad("Возраст", 8),
        rpad("Оценки", 20)
    );

    // цикл по всем студентам
    for (var i = 0; i < students.length; i++) {

        console.log(
            rpad(students[i]['name'], 15),
            rpad(students[i]['group'], 8),
            rpad(students[i]['age'], 8),
            rpad(students[i]['marks'], 20)
        );
    }

    console.log('\n'); // пустая строка в конце
};

// // вызов функции
// printStudents(groupmates);


var filterByGroup = function(students, group) {
    var result = [];

    // перебираем всех студентов
    for (var i = 0; i < students.length; i++) {

        // если группа совпадает — добавляем в результат
        if (students[i].group === group) {
            result.push(students[i]);
        }
    }

    return result; // возвращаем отфильтрованный список
};

var filtered = filterByGroup(groupmates, "БСТ52257");
printStudents(filtered);


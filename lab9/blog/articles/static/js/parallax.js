$(document).ready(function() {

    // переменная для хранения новой позиции по оси Y
    var yPosition;

    // текущее количество прокрученных пикселей
    var scrolled = 0;

    // получаем все картинки внутри блока параллакса
    var $parallaxElements = $('.icons-for-parallax img');

    // получаем логотип отдельно
    var $logo = $('.site-logo');

    // обработчик события прокрутки страницы
    $(window).scroll(function() {

        // узнаем, насколько страница прокручена вниз
        scrolled = $(window).scrollTop();

        // двигаем картинки параллакса
        for (var i = 0; i < $parallaxElements.length; i++) {

            // для каждой картинки рассчитываем смещение
            yPosition = scrolled * 0.15 * (i + 1);

            // устанавливаем новое положение
            $parallaxElements.eq(i).css({ top: yPosition });
        }

        // отдельно двигаем логотип с другой скоростью
        $logo.css({ top: scrolled * 0.4 });
    });
});
var foldBtns = document.getElementsByClassName("fold-button");

// перебираем все кнопки
for (var i = 0; i < foldBtns.length; i++) {
    foldBtns[i].addEventListener("click", function(e) {
        // находим родительский блок всей статьи
        var post = e.target.parentElement.parentElement;
        // если статья уже свернута
        if (post.className == "one-post folded") {
            // убираем класс folded
            post.className = "one-post";
            // меняем текст кнопки
            e.target.innerHTML = "Свернуть";
        }
        else {
            // добавляем класс folded
            post.className = "one-post folded";
            // меняем текст кнопки
            e.target.innerHTML = "Развернуть";
        }
    });

}
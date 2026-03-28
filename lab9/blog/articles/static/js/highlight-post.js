$(document).ready(function() {

    $('.one-post').hover(function(event) {

        $(event.currentTarget)
            .find('.one-post-shadow')
            .animate({ opacity: '0.1' }, 300);

    }, function(event) {

        $(event.currentTarget)
            .find('.one-post-shadow')
            .animate({ opacity: '0' }, 300);

    });

});

$(document).ready(function() {

    $('.site-logo').hover(function() {

        $(this).animate({
            width: "+=20",
            height: "+=20"
        }, 200);

    }, function() {

         $(this).animate({
            width: "-=20",
            height: "-=20"
        }, 200);

    });

});
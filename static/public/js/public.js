document.addEventListener('DOMContentLoaded', () => {
    const allAudios = document.querySelectorAll('audio');

    allAudios.forEach(audio => {
        audio.addEventListener('play', () => {
            allAudios.forEach(otherAudio => {
                if (otherAudio !== audio) {
                    otherAudio.pause()
                    otherAudio.currentTime = 0;
                }
            });
        });
    });


    const allWidgetsHeader = document.querySelectorAll('.widget-header');

    allWidgetsHeader.forEach(widgetHeader => {
        widgetHeader.addEventListener('click', () => {
            const targetWidgetBody = widgetHeader.nextElementSibling;
            if (!targetWidgetBody || !targetWidgetBody.classList.contains('widget-body')) return;
            
            const isOpen = targetWidgetBody.style.display === 'flex';
            
            const allWidgetsBody = document.querySelectorAll('.widget-body');
            allWidgetsBody.forEach(widgetBody => {
                widgetBody.style.display = 'none';
            });

            if (!isOpen) {
                targetWidgetBody.style.display = 'flex';
            }
        });
    });
});

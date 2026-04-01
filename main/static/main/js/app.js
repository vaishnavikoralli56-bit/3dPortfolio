document.querySelectorAll('.card').forEach(card => {
    card.addEventListener('mousemove', e => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        card.style.setProperty('--x', `${x}px`);
        card.style.setProperty('--y', `${y}px`);
    });

    card.addEventListener('mouseleave', () => {
        card.style.removeProperty('--x');
        card.style.removeProperty('--y');
    });
});

const contactButtons = document.querySelectorAll('.contact-btn, .btn');
const talkSection = document.getElementById('talk-section');

if (talkSection) {
    contactButtons.forEach(button => {
        button.addEventListener('click', () => {
            talkSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    });
}

const toggleMessagesBtn = document.getElementById('toggle-messages-btn');
const messagesPanel = document.getElementById('messages-panel');
if (toggleMessagesBtn && messagesPanel) {
    toggleMessagesBtn.addEventListener('click', () => {
        const isHidden = messagesPanel.hasAttribute('hidden');
        if (isHidden) {
            messagesPanel.removeAttribute('hidden');
            toggleMessagesBtn.textContent = 'Hide sent messages';
        } else {
            messagesPanel.setAttribute('hidden', '');
            toggleMessagesBtn.textContent = 'Show sent messages';
        }
    });
}

const projectVideos = document.querySelectorAll('.project-video');
projectVideos.forEach(video => {
    video.addEventListener('mouseenter', () => {
        video.play();
    });
    video.addEventListener('mouseleave', () => {
        video.pause();
        video.currentTime = 0;
    });
});

document.addEventListener('DOMContentLoaded', () => {
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = 'Découvrez les résumés ici';
    document.body.appendChild(tooltip);

    document.querySelectorAll('.time-slot').forEach((timeSlot) => {
        // Événement mouseenter (survol)
        timeSlot.addEventListener('mouseenter', (e) => {
            tooltip.classList.add('visible');
        });

        // Événement mousemove (suit le curseur)
        timeSlot.addEventListener('mousemove', (e) => {
            tooltip.style.left = e.clientX + 'px';
            tooltip.style.top = e.clientY + 'px';
        });

        // Événement mouseleave (quitter)
        timeSlot.addEventListener('mouseleave', () => {
            tooltip.classList.remove('visible');
        });

        timeSlot.addEventListener("click", (event) => {
            event.preventDefault();
            tooltip.classList.remove('visible');


            fetch("../summary/", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')  // Pour Django
                },
                body: JSON.stringify({'id': event.target.closest('.time-slot').id})
            })
            .then(response => response.json())
            .then(data => {
                showSummaryElement(data);
            })
            .catch(error => console.log(error));
        })
    })
})

function showSummaryElement(data){
    const modal = document.querySelector('dialog');
    modal.querySelector('.modal-title').textContent = data.session.title;
    modal.querySelector('.modal-hour').textContent = data.session.time_interval;
    addSummariesToModal(data);
    modal.showModal();
    modal.scrollTo({ top: 0, behavior: 'smooth' });
    
    modal.querySelector('button').addEventListener("click", () => modal.close());
}

function addSummariesToModal(data){
    const summariesContainer = document.querySelector(".modal-summaries");
    summariesContainer.innerHTML = '';   
    for (let [summaryId, summary] of Object.entries(data.summaries)){
        const summaryElement = document.createElement('div');
        summaryElement.className = "summary-infos";
        summaryElement.innerHTML = `<div class='speakers-coordinates-${summaryId}'></div>
                                    <p class="speaker-title">${summary.title}
                                    <p>${summary.content}</p>`;
        
        summariesContainer.appendChild(summaryElement);
        addSpeakersToSpeakersElement(summaryId, summary)   
    }
}

function addSpeakersToSpeakersElement(summaryId, summary){
    const speakersContainer = document.querySelector(`.speakers-coordinates-${summaryId}`);
    for (let speaker of summary.speakers_data) {
        const speakerElement = document.createElement('div');
        speakerElement.className = "speaker-coordinates";
        speakerElement.innerHTML = `<p>${speaker.name} ${speaker.surname}</p>
                                    <p class="speaker-affiliation">${speaker.affiliation}</p>`;
        speakersContainer.appendChild(speakerElement);
    }
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
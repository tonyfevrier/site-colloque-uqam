document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.time-slot').forEach((timeSlot) => {
        timeSlot.addEventListener("click", (event) => {
            event.preventDefault();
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
    const speakersContainer = modal.querySelector(".modal-speakers");
    speakersContainer.innerHTML = '';   

    for (let speaker of data.speakers){
        const speaker_summary = document.createElement('div');
        speaker_summary.className = "speaker-infos";
        speaker_summary.innerHTML = `<div class='speaker-coordinates'>
                                        <p>${speaker.name}</p>
                                        <p>${speaker.affiliation}</p>
                                     </div>
                                     <p class="speaker-title">${speaker.title}
                                     <p>${speaker.summary}</p>`;
    
        speakersContainer.appendChild(speaker_summary);
    }
    modal.showModal();
    modal.querySelector('button').addEventListener("click", () => modal.close());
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
document.addEventListener('DOMContentLoaded', () => {
    const dialog = document.querySelector('dialog');

    document.querySelectorAll('input').forEach((element) => {
        element.addEventListener('input', (event) => {
            alertEndInscription(dialog);
            event.target.value = '';
        });
    })
    document.querySelector('.inscription-btn').addEventListener('click', () => alertEndInscription(dialog));

    dialog.querySelector('button').addEventListener('click', () => dialog.close());


    /*const dialog = document.querySelector('dialog');
    alertNewAdress(dialog);
    dialog.querySelector('button').addEventListener('click', () => dialog.close());*/

});

function alertEndInscription(dialog){
    dialog.showModal();
}

/*
function alertNewAdress(dialog){
    const lastUrl = document.referrer;
    if (!lastUrl.endsWith("/program/")){
        dialog.showModal(); 
    }
}*/
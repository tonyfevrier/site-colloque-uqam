document.addEventListener('DOMContentLoaded', () => {
    const dialog = document.querySelector('dialog');
    alertNewAdress(dialog);
    dialog.querySelector('button').addEventListener('click', () => dialog.close());

});

function alertNewAdress(dialog){
    const lastUrl = document.referrer;
    if (!lastUrl.endsWith("/program/")){
        dialog.showModal(); 
    }
}
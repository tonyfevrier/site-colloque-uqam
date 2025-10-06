document.addEventListener('DOMContentLoaded', changeAdress);

function changeAdress(){
    const lastUrl = document.referrer;
    if (!lastUrl.endsWith("/program/")){
        const message = "!!! ATTENTION IMPORTANT ; CHANGEMENT DE LIEU !!! : l’événement ne se déroulera plus sur le site Henri Moissan, mais au niveau du Bâtiment LUMEN, situé à quelques mètres seulement. Un parking sera mis à votre disposition. ";
        alert(message);
    }
}
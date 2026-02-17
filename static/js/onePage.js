const titulos = [
    "Monstera Deliciosa",
    "Pothos Dorado",
    "Sansevieria",
    "Filodendro Brasil",
    "Cactus San Pedro",
    "Helecho de Boston",
    "Suculenta Echeveria",
    "Palmera Areca",
    "Lirio de la Paz",
    "Planta Jade"
];

const descripciones = [
    "Planta tropical con hojas grandes y fenestradas, ideal para interiores luminosos.",
    "Planta trepadora de fácil cuidado con hojas variegadas en tonos verdes y dorados.",
    "Resistente y tolerante a la sequía, perfecta para principiantes en jardinería.",
    "Variedad de filodendro con hojas verdes y amarillas, excelente para espacios interiores.",
    "Cactus columnar de crecimiento vertical, requiere poca agua y mucha luz.",
    "Helecho frondoso que prospera en ambientes húmedos y con luz indirecta.",
    "Pequeña suculenta con forma de rosa, perfecta para jardines de rocas.",
    "Palmera de interior elegante que purifica el aire y añade estilo tropical.",
    "Planta purificadora que florece en condiciones de poca luz y alta humedad.",
    "Suculenta robusta de hojas carnosas, símbolo de buena suerte y prosperidad."
];

const imagenes = [
    "/static/img/plantas/monstera.jpg",
    "/static/img/plantas/pothos.png",
    "/static/img/plantas/sansevieria.jpg",
    "/static/img/plantas/filodendro.jpg",
    "/static/img/plantas/cactus.jpg",
    "/static/img/plantas/helecho.jpg",
    "/static/img/plantas/echeveria.jpg",
    "/static/img/plantas/palmera.jpg",
    "/static/img/plantas/lirio.png",
    "/static/img/plantas/jade.jpg"
];

function getRandomIndex(max) {
    return Math.floor(Math.random() * max);
}

function createCard() {
    const indexTitulo = getRandomIndex(titulos.length);
    const indexDescripcion = getRandomIndex(descripciones.length);
    const indexImagen = getRandomIndex(imagenes.length);

    const card = document.createElement('div');
    card.className = 'col-md-4 mb-4 d-flex justify-content-center';
    card.innerHTML = `
        <div class="card h-100 shadow-sm">
            <img src="${imagenes[indexImagen]}" class="card-img-top" alt="${titulos[indexTitulo]}" style="height: 200px; object-fit: cover; width: 100%;">
            <div class="card-body">
                <h5 class="card-title">${titulos[indexTitulo]}</h5>
                <p class="card-text">${descripciones[indexDescripcion]}</p>
                <a href="#" class="btn btn-primary btn-sm">Ver más</a>
            </div>
        </div>
    `;
    
    return card;
}

const MAX_CARDS = 100;
let totalCards = 0;

window.addEventListener('scroll', () => {
    if((window.innerHeight + window.scrollY) >= document.body.offsetHeight) {
        loadCards();
    }
});

function loadCards() {
    const contenedor = document.getElementById('contenidoD');
    if (totalCards >= MAX_CARDS) {
        return;
    }
    const row = document.createElement('div');
    row.className = 'row justify-content-center';
    
    for (let i = 0; i < 3 && totalCards < MAX_CARDS; i++) {
        row.appendChild(createCard());
        totalCards++;
    }
    
    contenedor.appendChild(row);
}



window.addEventListener('DOMContentLoaded', () => {
    loadCards();
});

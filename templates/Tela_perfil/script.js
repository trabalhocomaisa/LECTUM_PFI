// script.js
document.addEventListener('DOMContentLoaded', function() {
    const editButton = document.getElementById('editButton');
    const editForm = document.getElementById('editForm');
    const profileSection = document.getElementById('profileSection');
    const profileForm = document.getElementById('profileForm');
    const cancelButton = document.getElementById('cancelButton');
    const storiesList = document.getElementById('storiesList');

    // Dados simulados de histórias (em uma app real, viriam de uma API)
    const stories = [
        {
            title: "Viagem ao Centro da Galáxia",
            date: "15/10/2023",
            reads: "1.234 leituras",
            description: "Uma aventura épica por planetas desconhecidos e segredos cósmicos."
        },
        {
            title: "O Mistério da Casa Assombrada",
            date: "02/09/2023",
            reads: "890 leituras",
            description: "Segredos sombrios revelados em uma mansão abandonada."
        },
        {
            title: "Amor em Tempos de IA",
            date: "20/07/2023",
            reads: "2.100 leituras",
            description: "Romance futurista entre humanos e inteligências artificiais."
        },
        {
            title: "A Última Batalha dos Dragões",
            date: "05/05/2023",
            reads: "567 leituras",
            description: "Fantasia medieval com dragões e heróis lendários."
        }
    ];

    // Função para popular a lista de histórias
    function populateStories() {
        storiesList.innerHTML = '';
        stories.forEach(story => {
            const storyCard = document.createElement('div');
            storyCard.classList.add('story-card');
            storyCard.innerHTML = `
                <h3 class="story-title">${story.title}</h3>
                <div class="story-meta">
                    <span>Publicado em: ${story.date}</span>
                    <span>${story.reads}</span>
                </div>
                <p class="story-description">${story.description}</p>
            `;
            storiesList.appendChild(storyCard);
        });
    }

    // Inicializar lista de histórias
    populateStories();

    // Função para mostrar o formulário de edição
    editButton.addEventListener('click', function() {
        profileSection.style.display = 'none';
        editForm.style.display = 'block';
    });

    // Função para cancelar edição
    cancelButton.addEventListener('click', function() {
        editForm.style.display = 'none';
        profileSection.style.display = 'block';
    });

    // Função para salvar alterações
    profileForm.addEventListener('submit', function(e) {
        e.preventDefault();

        // Atualizar campos do perfil
        document.getElementById('profileName').textContent = document.getElementById('nameInput').value;
        document.getElementById('profileBio').textContent = document.getElementById('bioInput').value;

        // Ocultar formulário e mostrar perfil atualizado
        editForm.style.display = 'none';
        profileSection.style.display = 'block';

        alert('Perfil atualizado com sucesso!'); // Feedback simples
    });

    // Interatividade: Clique na imagem para alterar (simulado)
    document.getElementById('profileImage').addEventListener('click', function() {
        alert('Clique para alterar a foto de perfil (funcionalidade simulada).');
    });

    // Exemplo de interatividade adicional: Clique em uma história para "ler" (simulado)
    storiesList.addEventListener('click', function(e) {
        if (e.target.closest('.story-card')) {
            alert('Abrindo história para leitura (funcionalidade simulada).');
        }
    });
});


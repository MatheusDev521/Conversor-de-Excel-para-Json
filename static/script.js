document.addEventListener('DOMContentLoaded', function() {
  const helpBtn = document.getElementById('helpBtn');
  const helpModal = document.getElementById('helpModal');
  const closeBtn = document.getElementById('closeHelp');

  // Abrir modal
  helpBtn.addEventListener('click', function() {
    helpModal.classList.add('show');
    document.body.style.overflow = 'hidden'; // Previne scroll do body
  });

  // Fechar modal
  function closeModal() {
    helpModal.classList.remove('show');
    document.body.style.overflow = 'auto'; // Restaura scroll do body
  }

  closeBtn.addEventListener('click', closeModal);

  // Fechar clicando fora do modal
  helpModal.addEventListener('click', function(e) {
    if (e.target === helpModal) {
      closeModal();
    }
  });

  // Fechar com tecla ESC
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape' && helpModal.classList.contains('show')) {
      closeModal();
    }
  });
});



                
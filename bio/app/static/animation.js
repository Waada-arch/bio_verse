// CRISPR Simulator Interactions
document.addEventListener('DOMContentLoaded', () => {
    const dnaCanvas = document.getElementById('dnaCanvas');
    
    // Generate interactive DNA strand
    for (let i = 0; i < 20; i++) {
        const node = document.createElement('div');
        node.className = 'gene-node';
        node.style.left = `${i * 60}px`;
        node.dataset.position = i;
        dnaCanvas.appendChild(node);
    }

    // Drag and drop functionality
    document.querySelectorAll('.tool-item').forEach(item => {
        item.addEventListener('dragstart', e => {
            e.dataTransfer.setData('text/plain', e.target.dataset.gene);
        });
    });

    dnaCanvas.addEventListener('dragover', e => {
        e.preventDefault();
        dnaCanvas.style.backgroundColor = '#f0f0f0';
    });

    dnaCanvas.addEventListener('drop', e => {
        e.preventDefault();
        const tool = e.dataTransfer.getData('text/plain');
        const position = Math.floor((e.clientX - dnaCanvas.offsetLeft) / 60);
        // Handle gene editing logic here
    });
});
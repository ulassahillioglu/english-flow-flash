// Word view page - Record button
const recordBtn = document.getElementById('record-btn');
if (recordBtn) {
    recordBtn.addEventListener('click', async () => {
        const body = {
            input1: document.getElementById('input1').value,
            input2: document.getElementById('input2').value,
            input3: document.getElementById('input3').value,
            notes: document.getElementById('notes').value
        };
        const wordId = window.location.pathname.split('/')[2];
        const res = await fetch(`/word/${wordId}/save`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(body)
        });
        if (res.ok) {
            const orig = recordBtn.textContent;
            recordBtn.textContent = 'Saved ✓';
            recordBtn.style.background = '#3B6D11';
            setTimeout(() => {
                recordBtn.textContent = orig;
                recordBtn.style.background = '';
            }, 1500);
        } else {
            alert('Error saving. Please try again.');
        }
    });
}

// Clear button
const clearBtn = document.getElementById('clear-btn');
if (clearBtn) {
    clearBtn.addEventListener('click', async () => {
        if (!confirm('Clear all data for this word?')) return;
        const wordId = window.location.pathname.split('/')[2];
        await fetch(`/word/${wordId}/clear`, { method: 'POST' });
        location.reload();
    });
}

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    const card = document.querySelector('[data-prev]');
    if (!card) return;
    if (e.key === 'ArrowLeft' && card.dataset.prev) {
        location.href = `/word/${card.dataset.prev}`;
    }
    if (e.key === 'ArrowRight' && card.dataset.next) {
        location.href = `/word/${card.dataset.next}`;
    }
});

// List view - auto submit on dropdown change
['tier-filter', 'type-filter'].forEach(id => {
    const el = document.getElementById(id);
    if (el) {
        el.addEventListener('change', () => el.closest('form').submit());
    }
});

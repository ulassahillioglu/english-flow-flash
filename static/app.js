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

// Real-time sync between foreignObject inputs and usage list items
const updateUsageList = () => {
    const wordText = document.getElementById('word-text');
    if (!wordText) return;
    const word = wordText.textContent;

    for (let i = 1; i <= 3; i++) {
        const input = document.getElementById(`input${i}`);
        const usageItem = document.getElementById(`usage-${i}`);
        const usageText = document.getElementById(`usage-${i}-text`);
        if (input && usageItem && usageText) {
            const val = input.value.trim();
            if (val) {
                usageItem.classList.remove('hidden');
                usageText.textContent = val;
            } else {
                usageItem.classList.add('hidden');
                usageText.textContent = '';
            }
        }
    }
};

['input1', 'input2', 'input3'].forEach(id => {
    const el = document.getElementById(id);
    if (el) {
        el.addEventListener('input', updateUsageList);
    }
});

// Initial sync on page load
document.addEventListener('DOMContentLoaded', updateUsageList);

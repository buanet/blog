// Override LoveIt's scroll and URL triggers. Keep the theme's Utterances integration.
export default function initComments(theme, systems) {
    const root = document.getElementById('comments');
    const widget = root?.querySelector('#utterances');
    if (!widget) return;
    root.removeAttribute('data-pending');

    const notice = document.createElement('div');
    notice.className = 'comment-notice';
    const heading = document.createElement('h2');
    heading.textContent = 'Kommentare';
    const info = document.createElement('p');
    info.id = 'comment-privacy';
    info.textContent = 'Die Kommentarfunktion ist über die externen Dienste Utterances und GitHub eingebunden. Damit die Kommentare geladen und angezeigt werden können, muss dein Browser Daten wie deine IP-Adresse an diese Dienste übermitteln.';
    const privacy = document.createElement('a');
    privacy.href = '/datenschutz/#kommentare';
    privacy.textContent = 'Datenschutz bei Kommentaren';
    info.append(' ', privacy);
    const label = document.createElement('label');
    const consent = document.createElement('input');
    consent.type = 'checkbox';
    consent.required = true;
    consent.autocomplete = 'off';
    consent.setAttribute('aria-describedby', info.id);
    label.append(consent, 'Ich habe den Hinweis gelesen und bin einverstanden.');
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = 'Kommentarfunktion jetzt laden';
    button.disabled = true;
    consent.addEventListener('change', () => {
        button.disabled = !consent.checked;
    });
    button.setAttribute('aria-controls', 'utterances');
    const status = document.createElement('div');
    status.setAttribute('role', 'status');
    notice.append(heading, info, label, button, status);
    widget.before(notice);

    button.addEventListener('click', async () => {
        if (!consent.checked || button.disabled) return;
        consent.disabled = true;
        button.disabled = true;
        status.textContent = 'Kommentare werden geladen …';
        try {
            const module = await systems.find(system => system.name === 'utterances').load();
            module.default(theme);
            const script = widget.querySelector('script');
            await new Promise((resolve, reject) => {
                script.onload = resolve;
                script.onerror = reject;
            });
            notice.remove();
        } catch {
            widget.replaceChildren();
            status.textContent = 'Kommentare konnten nicht geladen werden. Bitte versuche es erneut.';
            consent.disabled = false;
            button.disabled = !consent.checked;
        }
    });
}

const form = document.querySelector('form');
const status = document.querySelector('#status');
const submit = form.querySelector('button');

form.addEventListener('submit', async event => {
  event.preventDefault();
  const { email, name, consent } = Object.fromEntries(new FormData(form));
  if (!/^[a-z0-9._+-]+@example\.invalid$/i.test(email)) {
    status.textContent = 'Saisissez une adresse fictive en @example.invalid.';
    return;
  }
  submit.disabled = true;
  try {
    const response = await fetch('/api/signup', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, name, consent: consent === 'on' }),
    });
    if (!response.ok || (await response.json()).dispatch !== false) throw new Error();
    form.reset();
    status.textContent = 'Demande de test enregistrée. Aucun e-mail envoyé.';
  } catch {
    status.textContent = 'L’inscription de test est indisponible. Réessayez.';
  } finally {
    submit.disabled = false;
  }
});

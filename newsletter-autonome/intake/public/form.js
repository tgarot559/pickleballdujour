const signup=document.querySelector('#signup');
const withdraw=document.querySelector('#withdraw');
const status=document.querySelector('#status');
const receiptLink=document.querySelector('#receipt');
const signupButton=signup.querySelector('button');
const receipt=new URLSearchParams(location.hash.slice(1)).get('retrait');
const contest=document.querySelector('#contest');
const contestClosesAt=new Date('2026-12-20T23:59:59+01:00');
if (receipt || Date.now()>contestClosesAt.getTime()) contest.hidden=true;

async function post(path, body) {
  const response=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  if (!response.ok) throw new Error();
  return response.json();
}

if (receipt) {
  signup.hidden=true;
  withdraw.hidden=false;
  history.replaceState(null,'',location.pathname);
  withdraw.addEventListener('submit',async event=>{
    event.preventDefault();
    const button=withdraw.querySelector('button');
    button.disabled=true;
    try {
      await post('/api/withdraw',{receipt});
      withdraw.hidden=true;
      status.textContent='Si une demande était associée à ce lien, elle a été retirée.';
    } catch {
      status.textContent='Le retrait a échoué. Réessayez.';
      button.disabled=false;
    }
  });
} else {
  let widget;
  let challenge='';
  function invalidateChallenge() {
    challenge='';
    signupButton.disabled=true;
  }
  async function prepare() {
    const response=await fetch('/api/config');
    if (!response.ok || !window.turnstile) throw new Error();
    const {sitekey,testMode}=await response.json();
    if (testMode) status.textContent='Recette en cours. Seules les adresses fictives en @example.invalid sont acceptées.';
    widget=window.turnstile.render('#challenge',{
      sitekey,size:'flexible',appearance:'interaction-only',action:'newsletter_signup',
      callback(token) {
        challenge=token;
        signupButton.disabled=false;
      },
      'expired-callback':invalidateChallenge,
      'error-callback':invalidateChallenge,
    });
  }
  prepare().catch(()=>{status.textContent='Le formulaire est temporairement indisponible.';});
  signup.addEventListener('submit',async event=>{
    event.preventDefault();
    if (!challenge) return;
    signupButton.disabled=true;
    const {email,consent}=Object.fromEntries(new FormData(signup));
    try {
      const {receipt}=await post('/api/signup',{email,consent:consent==='on',challenge});
      receiptLink.href='/?retirer=1#retrait='+receipt;
      receiptLink.hidden=false;
      signup.reset();
      signup.hidden=true;
      status.textContent='Merci, votre demande est enregistrée. Votre inscription sera effective après confirmation. Si vous aviez déjà fait une demande, gardez votre premier lien de retrait.';
    } catch {
      status.textContent='La demande a échoué. Réessayez après la vérification.';
      invalidateChallenge();
      window.turnstile.reset(widget);
    }
  });
}

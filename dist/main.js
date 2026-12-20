'use strict';
// Configure a same-origin POST endpoint only after setting up the school inbox.
// An empty value keeps all information local until a parent opens their mail app.
const enquiryEndpoint = '';

const menu = document.querySelector('.toggle');
const nav = document.querySelector('#nav');
const dropdown = nav.querySelector('.drop');
const toggle = dropdown.querySelector('button');
const options = dropdown.querySelector('#options');
const mobile = matchMedia('(max-width:1160px)');
const expanded = el => el.getAttribute('aria-expanded') === 'true';
function showOptions(open) {
  toggle.setAttribute('aria-expanded', String(open));
  options.hidden = !open;
}
function showMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  if (!open) showOptions(false);
}
menu.addEventListener('click', () => showMenu(!expanded(menu)));
toggle.addEventListener('click', () => showOptions(!expanded(toggle)));
mobile.addEventListener('change', () => showMenu(false));
document.addEventListener('click', e => {
  if (!dropdown.contains(e.target)) showOptions(false);
  if (!e.target.closest('header') || e.target.closest('a')) showMenu(false);
});
document.addEventListener('focusin', e => {
  if (!dropdown.contains(e.target)) showOptions(false);
  if (!e.target.closest('header')) showMenu(false);
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (expanded(toggle)) {
    showOptions(false);
    toggle.focus();
  } else if (expanded(menu)) {
    showMenu(false);
    menu.focus();
  }
});

const viewer = document.querySelector('dialog');
if (viewer) {
  const tiles = [...document.querySelectorAll('.tile')];
  let active = 0;
  function render(index) {
    active = (index + tiles.length) % tiles.length;
    const tile = tiles[active];
    const photo = tile.querySelector('img');
    const enlarged = viewer.querySelector('img');
    enlarged.alt = photo.alt;
    enlarged.src = photo.src;
    viewer.querySelector('h2').textContent = tile.querySelector('strong').textContent;
    viewer.querySelector('p').textContent = tile.lastElementChild.textContent;
    viewer.querySelector('[aria-live]').textContent = (active + 1) + ' of ' + tiles.length;
  }
  tiles.forEach((tile,i) => tile.addEventListener('click', () => {
    render(i);
    viewer.showModal();
  }));
  viewer.querySelectorAll('[data-move]').forEach(btn => {
    btn.onclick = () => render(active + Number(btn.dataset.move));
  });
  viewer.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') render(active-1);
    if (e.key === 'ArrowRight') render(active+1);
  });
  viewer.addEventListener('click', e => {
    if (e.target === viewer) viewer.close();
  });
}

const form = document.querySelector('.enquiry');
if (form) {
  const submit = form.querySelector('.submit');
  const draft = form.querySelector('.draft');
  const result = form.querySelector('.result');
  const preview = draft.querySelector('textarea');
  const controls = [...form.querySelectorAll('[name]')];
  const labels = {name:'Name',email:'Email',telephone:'Telephone',child:'Child’s name',programme:'Programme',message:'Message'};
  const admissions = form.dataset.kind === 'admissions';
  const subject = admissions ? '2026 admissions enquiry' : 'School enquiry';
  if (admissions) {
    const choice = new URLSearchParams(location.search).get('programme');
    const select = form.elements.programme;
    if ([...select.options].some(o => o.value === choice)) select.value = choice;
  }
  if (enquiryEndpoint) {
    form.querySelector('.mode').textContent = 'Send your enquiry to the school. Please leave out sensitive information.';
    submit.querySelector('span').textContent = 'Send enquiry';
  }
  form.noValidate = true;
  submit.disabled = false;
  function validate(field) {
    const value = field.value.trim();
    let error = '';
    if (field.required && !value) {
      error = field.name === 'programme' ? 'Choose a programme.' : 'Please fill in this field.';
    } else if (value && field.type === 'tel') {
      const digits = value.replace(/[\s().-]/g,'');
      if (!/^\+?[0-9]{7,15}$/.test(digits)) error = 'Enter a valid telephone number with 7 to 15 digits.';
    } else if (field.type === 'email' && (field.validity.typeMismatch || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value))) {
      error = 'Enter an email address such as name@example.com.';
    } else if (['name','child'].includes(field.name) && !/\p{L}/u.test(value)) {
      error = 'Enter a name using letters.';
    }
    const feedback = document.getElementById(field.id+'-error');
    feedback.textContent = error;
    field.setAttribute('aria-invalid', String(Boolean(error)));
    field.setAttribute('aria-describedby', feedback.id);
    return !error;
  }
  function status(text,bad=false) {
    result.classList.toggle('bad',bad);
    result.textContent = text;
  }
  function clearDraft() {
    draft.hidden = true;
    draft.querySelector('details').open = false;
    draft.querySelector('.launch').removeAttribute('href');
    draft.querySelector('[role=status]').textContent = '';
    preview.value = '';
    status('');
  }
  for (const field of controls) {
    field.addEventListener('input', () => {
      clearDraft();
      if (field.getAttribute('aria-invalid') === 'true') validate(field);
    });
  }
  draft.querySelector('.copy').onclick = async () => {
    const message = draft.querySelector('[role=status]');
    try {
      await navigator.clipboard.writeText(preview.value);
      message.textContent = 'Copied.';
    } catch {
      preview.focus();
      preview.select();
      message.textContent = 'Select Copy on your device.';
    }
  };
  function prepare(data) {
    const lines = Object.entries(data).filter(([,v]) => v).map(([k,v]) => labels[k]+': '+v);
    const body = ['Hello Chamomile Springs Academy,','',...lines].join('\r\n');
    preview.value = body;
    draft.querySelector('.launch').href = 'mailto:info@chamomileacademy.co.ke?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
    draft.hidden = false;
  }
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (submit.disabled) return;
    clearDraft();
    const invalid = controls.filter(field => !validate(field));
    if (invalid.length) {
      status('Please check the highlighted fields.',true);
      invalid[0].focus();
      return;
    }
    const data = Object.fromEntries(controls.map(field => [field.name,field.tagName === 'SELECT' ? field.selectedOptions[0].textContent : field.value.trim()]));
    if (!enquiryEndpoint) {
      prepare(data);
      status('Your draft is ready. Open your email app and press Send to complete your enquiry. Nothing has been sent yet.');
      result.focus();
      return;
    }
    submit.disabled = true;
    controls.forEach(field => field.disabled = true);
    status('Sending your enquiry…');
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(),15000);
    try {
      const response = await fetch(enquiryEndpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:form.dataset.kind,...data}),signal:controller.signal});
      if (!response.ok || (await response.json()).ok !== true) throw new Error();
      status('Your enquiry has been received. Thank you for contacting us.');
      form.reset();
    } catch {
      status('We could not confirm receipt. You can use the email draft below or call 0116060044.',true);
      prepare(data);
    } finally {
      clearTimeout(timeout);
      submit.disabled = false;
      controls.forEach(field => field.disabled = false);
      result.focus();
    }
  });
}

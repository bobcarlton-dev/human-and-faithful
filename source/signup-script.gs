// Human and Faithful: email signups and resource suggestions.
// Signups: adds a row to the Signups tab and sends a short welcome email from your Gmail.
// Suggestions: adds a row to the Suggestions tab and emails you about it.

const SHEET_NAME = 'Signups';

const CAL = 'https://calendly.com/bob-carlton-ji5n';

const EMAILS = {
  en: {
    subject: 'Thanks for signing up',
    lines: (name) => [
      `Hi${name ? ' ' + name : ''},`,
      `Thanks for signing up for Human and Faithful. I'm glad you're here.`,
      `Many of us are trying to figure out what AI means for our families and our faith. I built the site to help with that, and I'll write a few times a year when I add new guides, prayers or resources.`,
      `If you'd like to talk about any of it, I'd love to meet you on Zoom.`,
      {cal: 'Schedule a time to talk with me'},
      `You can also just reply to this email.`,
      `Bob`
    ]
  },
  es: {
    subject: 'Gracias por suscribirte',
    lines: (name) => [
      `Hola${name ? ' ' + name : ''}:`,
      `Gracias por suscribirte a Humanos y fieles. Me alegra mucho que estés aquí.`,
      `Muchos estamos tratando de entender qué significa la IA para nuestras familias y nuestra fe. Hice este sitio para ayudar con eso, y escribiré algunas veces al año cuando agregue nuevas guías, oraciones o recursos.`,
      `Si quieres conversar sobre algo de esto, me encantaría conocerte por Zoom.`,
      {cal: 'Agenda una conversación conmigo'},
      `También puedes simplemente responder a este correo.`,
      `Bob`
    ]
  }
};

function plain(lines) {
  return lines.map(l => typeof l === 'string' ? l : l.cal + ': ' + CAL).join('\n\n');
}
function html(lines) {
  const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/[\u0080-\uFFFF]/g, c => '&#' + c.charCodeAt(0) + ';');
  return '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#222">' +
    lines.map(l => typeof l === 'string' ? '<p>' + esc(l) + '</p>' : '<p><a href="' + CAL + '">' + esc(l.cal) + '</a></p>').join('') +
    '</div>';
}

function doPost(e) {
  let d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { return reply(false); }
  if (d.website) return reply(true); // spam trap
  if (d.type === 'suggest') return suggest(d);

  const email = String(d.email || '').trim().toLowerCase().slice(0, 254);
  const name = String(d.name || '').trim().slice(0, 80);
  const lang = d.lang === 'es' ? 'es' : 'en';
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return reply(false);

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);
    const last = sheet.getLastRow();
    if (last > 1) {
      const emails = sheet.getRange(2, 3, last - 1, 1).getValues().flat();
      if (emails.includes(email)) return reply(true); // already on the list
    }
    sheet.appendRow([new Date(), name, email, lang === 'es' ? 'Spanish' : 'English', '']);
    const row = sheet.getLastRow();

    const m = EMAILS[lang];
    const lines = m.lines(name);
    GmailApp.sendEmail(email, m.subject, plain(lines), { name: 'Bob Carlton', htmlBody: html(lines) });
    sheet.getRange(row, 5).setValue(new Date());
  } finally {
    lock.releaseLock();
  }
  return reply(true);
}

function suggest(d) {
  const title = String(d.title || '').trim().slice(0, 200);
  if (!title) return reply(false);
  const link = String(d.link || '').trim().slice(0, 500);
  const why = String(d.why || '').trim().slice(0, 2000);
  let from = String(d.email || '').trim().slice(0, 254);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(from)) from = '';
  const lang = d.lang === 'es' ? 'Spanish' : 'English';

  const sheet = SpreadsheetApp.getActive().getSheetByName('Suggestions');
  sheet.appendRow([new Date(), title, link, why, from, lang]);

  const me = Session.getEffectiveUser().getEmail();
  const body = [
    'Someone suggested a resource on Human and Faithful.',
    'What is it? ' + title,
    'Link: ' + (link || '(none)'),
    'Why does it help? ' + (why || '(not given)'),
    'Their email: ' + (from || '(not given)'),
    'Language: ' + lang,
    'All suggestions: ' + SpreadsheetApp.getActive().getUrl()
  ].join('\n\n');
  const opts = { name: 'Human and Faithful' };
  if (from) opts.replyTo = from;
  GmailApp.sendEmail(me, 'New suggestion: ' + title, body, opts);
  return reply(true);
}

function reply(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok }))
    .setMimeType(ContentService.MimeType.JSON);
}

// Run these from the editor to test. Each adds a test row and emails you.
function testSuggestion() {
  doPost({ postData: { contents: JSON.stringify({ type: 'suggest', title: 'Test suggestion', link: 'https://example.com', why: 'Just a test.', lang: 'en' }) } });
}

function testSignup() {
  doPost({ postData: { contents: JSON.stringify({ email: Session.getActiveUser().getEmail(), name: 'Test', lang: 'en' }) } });
}

import {prepareHeld} from './storage.mjs';

const parisHour = new Intl.DateTimeFormat('fr-FR', {
  timeZone: 'Europe/Paris', hour: '2-digit', hourCycle: 'h23',
});

function publicationTime(edition) {
  if (typeof edition !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(edition)) throw new RangeError();
  const day = new Date(edition + 'T08:23:00Z');
  if (Number.isNaN(+day) || day.toISOString().slice(0, 10) !== edition || day.getUTCDay() !== 0) throw new RangeError();
  const offset = Number(parisHour.formatToParts(day).find(part => part.type === 'hour').value) - 8;
  return new Date(+day - offset * 3_600_000).toISOString();
}

async function validateCampaign(input) {
  const {edition, subject, body} = input ?? {};
  const scheduledAt = publicationTime(edition);
  if (typeof subject !== 'string' || !subject.trim() || subject.length > 200 ||
      typeof body !== 'string' || !body.trim() || body.length > 40000) throw new RangeError();
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(JSON.stringify([subject, body])));
  const hash = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, '0')).join('');
  return {edition, subject, body, scheduledAt, hash};
}

export async function saveCampaign(db, input) {
  const {edition, subject, body, scheduledAt, hash} = await validateCampaign(input);
  const [campaign] = await db.batch([
    db.prepare(`INSERT INTO campaign(edition,subject,content_digest,state) VALUES(?,?,?,'draft')
      ON CONFLICT(edition) DO UPDATE SET subject=excluded.subject,content_digest=excluded.content_digest
      WHERE campaign.state='draft'`).bind(edition, subject, hash),
    db.prepare(`INSERT INTO campaign_content(edition,body,scheduled_at)
      SELECT edition,?,? FROM campaign WHERE edition=? AND state='draft' AND content_digest=?
      ON CONFLICT(edition) DO UPDATE SET body=excluded.body,scheduled_at=excluded.scheduled_at`).bind(body, scheduledAt, edition, hash),
  ]);
  return {changed:campaign.meta.changes, content_digest:hash, scheduled_at:scheduledAt};
}

export async function approveCampaign(db, input) {
  const {edition, hash} = await validateCampaign(input);
  const result = await db.prepare(`UPDATE campaign SET state='approved',approved_at=CURRENT_TIMESTAMP
    WHERE edition=? AND state='draft' AND content_digest=?
    AND EXISTS(SELECT 1 FROM campaign_content WHERE edition=campaign.edition)`).bind(edition, hash).run();
  return {changed:result.meta.changes};
}

export async function runPreparation(db, now) {
  const time = now.toISOString();
  const welcome = await prepareHeld(db, 'welcome', 'initial');
  const {results} = await db.prepare(`SELECT c.edition FROM campaign c JOIN campaign_content d USING(edition)
    WHERE c.state='approved' AND d.scheduled_at<=? ORDER BY d.scheduled_at`).bind(time).all();
  let newsletterAdded = 0;
  for (const {edition} of results) newsletterAdded += (await prepareHeld(db, 'newsletter', edition)).added;
  await db.prepare(`INSERT INTO preview_job(triggered_at,welcome_added,newsletter_added) VALUES(?,?,?)`)
    .bind(time, welcome.added, newsletterAdded).run();
  return {welcomeAdded:welcome.added, newsletterAdded, dispatch:false};
}

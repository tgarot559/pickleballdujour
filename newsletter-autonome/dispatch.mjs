// Pure planning module. No network, credentials, or live sending.
export function planMessage({subscriber, suppressed=false, kind, campaign, edition}) {
 if (!subscriber || subscriber.status !== 'active' || !subscriber.consent_at || !subscriber.consent_evidence || suppressed) return {eligible:false,reason:'consent_or_suppression'};
 if (kind === 'welcome' && subscriber.welcome_state !== 'not_sent') return {eligible:false,reason:'welcome_history'};
 if (kind === 'newsletter' && (!campaign || campaign.edition !== edition || campaign.state !== 'approved' || !campaign.approved_at || !campaign.content_digest)) return {eligible:false,reason:'approval'};
 if (!['welcome','newsletter'].includes(kind) || !edition || !subscriber.id) return {eligible:false,reason:'invalid'};
 return {eligible:true,state:'held',deduplicationKey:JSON.stringify([subscriber.id,kind,edition])};
}
export function transportStatus() { return {enabled:false,reason:'Provider integration and production approval pending'}; }

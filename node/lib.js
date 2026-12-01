import { ApifyClient } from 'apify-client';

export function requireToken() {
  const token = (process.env.APIFY_TOKEN || '').trim();
  if (!token) {
    console.error(
      'APIFY_TOKEN is not set. Create a token at https://console.apify.com/settings/integrations and export it.',
    );
    process.exit(1);
  }
  return token;
}

export function client() {
  return new ApifyClient({ token: requireToken() });
}

/** Start an Actor, wait for it to finish, and return dataset items. */
export async function runActor(actorId, runInput) {
  const run = await client().actor(actorId).call(runInput);
  if (!run.defaultDatasetId) {
    throw new Error(`${actorId} finished without a default dataset.`);
  }
  const { items } = await client().dataset(run.defaultDatasetId).listItems();
  return items;
}

export function printItems(items, { limit } = {}) {
  const shown = limit == null ? items : items.slice(0, limit);
  console.log(JSON.stringify(shown, null, 2));
  if (limit != null && items.length > limit) {
    console.error(`... ${items.length - limit} more items (${items.length} total)`);
  }
}

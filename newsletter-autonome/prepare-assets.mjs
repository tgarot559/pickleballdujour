import { copyFile, mkdir } from 'node:fs/promises';

const assets = new URL('./.preview-assets/', import.meta.url);
await mkdir(assets, { recursive: true });
for (const name of ['index.html', 'ui.mjs', 'demo.mjs', 'dispatch.mjs', 'preview-client.mjs', 'signup.html', 'signup.mjs']) {
  await copyFile(new URL(name, import.meta.url), new URL(name, assets));
}

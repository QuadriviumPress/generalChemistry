import { webPhoto } from '@quadriviumpress/myst-tools/web-photos';

for (const name of ['sublimation', 'deposition']) {
  await webPhoto('images/replacements/iodine-' + name + '.jpg');
}
